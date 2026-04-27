"""
SEO Tools for Migration
- Генерация 301-редиректов
- Создание sitemap.xml
- Создание robots.txt
- Проверка SEO после миграции
"""

import json
from pathlib import Path
from typing import Dict, List
from datetime import datetime
from urllib.parse import urlparse


class RedirectGenerator:
    """Генератор 301-редиректов для миграции"""
    
    def __init__(self, donor_base: str, bitrix_base: str):
        self.donor_base = donor_base.rstrip('/')
        self.bitrix_base = bitrix_base.rstrip('/')
        self.redirects = []
    
    def add_redirect(self, old_url: str, new_url: str, type: str = '301'):
        """Добавить редирект"""
        self.redirects.append({
            'type': type,
            'old': old_url,
            'new': new_url,
        })
    
    def add_redirects_from_mapping(self, mapping: List[Dict]):
        """Добавить редиректы из маппинга"""
        for item in mapping:
            self.add_redirect(
                item.get('old', item.get('donor', '')),
                item.get('new', item.get('bitrix', '')),
                item.get('type', '301')
            )
    
    def generate_htaccess(self, output_path: str = None) -> str:
        """Генерация правил для .htaccess (Apache)"""
        lines = [
            "# 301 Redirects for Site Migration",
            f"# Generated: {datetime.now().isoformat()}",
            f"# From: {self.donor_base}",
            f"# To: {self.bitrix_base}",
            "",
            "RewriteEngine On",
            ""
        ]
        
        for redirect in self.redirects:
            # Извлекаем путь из URL
            old_parsed = urlparse(redirect['old'])
            new_parsed = urlparse(redirect['new'])
            
            old_path = old_parsed.path
            if old_parsed.query:
                old_path += '?' + old_parsed.query
            
            new_path = new_parsed.path
            if new_parsed.query:
                new_path += '?' + new_parsed.query
            
            # Apache mod_rewrite
            lines.append(f"RewriteRule ^{old_path.lstrip('/')}$ {new_path} [R={redirect['type']},L]")
        
        content = '\n'.join(lines)
        
        if output_path:
            Path(output_path).write_text(content, encoding='utf-8')
            print(f"[OK] .htaccess сохранен: {output_path}")
        
        return content
    
    def generate_nginx(self, output_path: str = None) -> str:
        """Генерация правил для nginx"""
        lines = [
            "# 301 Redirects for Site Migration",
            f"# Generated: {datetime.now().isoformat()}",
            f"# From: {self.donor_base}",
            f"# To: {self.bitrix_base}",
            ""
        ]
        
        for redirect in self.redirects:
            old_parsed = urlparse(redirect['old'])
            new_parsed = urlparse(redirect['new'])
            
            old_path = old_parsed.path
            new_path = new_parsed.path
            
            # nginx location
            lines.append(f"location = {old_path} {{")
            lines.append(f"    return {redirect['type']} {new_path};")
            lines.append("}")
        
        content = '\n'.join(lines)
        
        if output_path:
            Path(output_path).write_text(content, encoding='utf-8')
            print(f"[OK] nginx.conf сохранен: {output_path}")
        
        return content
    
    def generate_bitrix_redirects(self, output_path: str = None) -> str:
        """Генерация редиректов для Битрикс (urlrewrite.php)"""
        lines = [
            "<?php",
            "// 301 Redirects for Site Migration",
            f"// Generated: {datetime.now().isoformat()}",
            "",
            "$arUrlRewrite = array(",
        ]
        
        for redirect in self.redirects:
            old_parsed = urlparse(redirect['old'])
            new_parsed = urlparse(redirect['new'])
            
            old_path = old_parsed.path.lstrip('/')
            new_path = new_parsed.geturl()
            
            lines.append("    array(")
            lines.append(f"        'CONDITION' => '#^\\/{old_path}#',")
            lines.append(f"        'RULE' => '',")
            lines.append(f"        'ID' => 'migration_redirect',")
            lines.append(f"        'PATH' => '{new_path}',")
            lines.append(f"        'STATUS' => '{redirect['type']}',")
            lines.append("    ),")
        
        lines.extend([
            ");",
            "",
            "?>",
        ])
        
        content = '\n'.join(lines)
        
        if output_path:
            Path(output_path).write_text(content, encoding='utf-8')
            print(f"[OK] urlrewrite.php сохранен: {output_path}")
        
        return content
    
    def generate_csv(self, output_path: str = None) -> str:
        """Генерация CSV для импорта"""
        lines = ["old_url,new_url,redirect_type"]
        
        for redirect in self.redirects:
            lines.append(f"{redirect['old']},{redirect['new']},{redirect['type']}")
        
        content = '\n'.join(lines)
        
        if output_path:
            Path(output_path).write_text(content, encoding='utf-8')
            print(f"[OK] redirects.csv сохранен: {output_path}")
        
        return content
    
    def save_all(self, output_dir: str):
        """Сохранить все форматы"""
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        self.generate_htaccess(output_dir / "redirects.htaccess")
        self.generate_nginx(output_dir / "redirects.nginx")
        self.generate_bitrix_redirects(output_dir / "urlrewrite.php")
        self.generate_csv(output_dir / "redirects.csv")
        
        # JSON для отчета
        json_path = output_dir / "redirects.json"
        json_path.write_text(
            json.dumps(self.redirects, ensure_ascii=False, indent=2),
            encoding='utf-8'
        )
        print(f"[OK] redirects.json сохранен: {json_path}")


class SitemapGenerator:
    """Генератор sitemap.xml"""
    
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip('/')
        self.urls = []
    
    def add_url(self, path: str, lastmod: str = None, 
                changefreq: str = 'weekly', priority: float = 0.5):
        """Добавить URL в sitemap"""
        self.urls.append({
            'loc': f"{self.base_url}{path}",
            'lastmod': lastmod or datetime.now().strftime('%Y-%m-%d'),
            'changefreq': changefreq,
            'priority': priority,
        })
    
    def add_urls_from_migration_report(self, report_path: str):
        """Добавить URL из отчета миграции"""
        try:
            report = json.loads(Path(report_path).read_text(encoding='utf-8'))
            
            for page in report:
                if page.get('success'):
                    self.add_url(
                        path=page.get('bitrix_path', ''),
                        lastmod=page.get('timestamp', '')[:10],
                        changefreq='weekly',
                        priority=0.5
                    )
        except Exception as e:
            print(f"[WARN] Ошибка чтения отчета: {e}")
    
    def generate_xml(self, output_path: str = None) -> str:
        """Генерация sitemap.xml"""
        lines = [
            '<?xml version="1.0" encoding="UTF-8"?>',
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
        ]
        
        for url in self.urls:
            lines.append("  <url>")
            lines.append(f"    <loc>{url['loc']}</loc>")
            lines.append(f"    <lastmod>{url['lastmod']}</lastmod>")
            lines.append(f"    <changefreq>{url['changefreq']}</changefreq>")
            lines.append(f"    <priority>{url['priority']}</priority>")
            lines.append("  </url>")
        
        lines.append("</urlset>")
        
        content = '\n'.join(lines)
        
        if output_path:
            Path(output_path).write_text(content, encoding='utf-8')
            print(f"[OK] sitemap.xml сохранен: {output_path}")
        
        return content
    
    def generate_txt(self, output_path: str = None) -> str:
        """Генерация sitemap.txt (простой список URL)"""
        lines = [url['loc'] for url in self.urls]
        content = '\n'.join(lines)
        
        if output_path:
            Path(output_path).write_text(content, encoding='utf-8')
            print(f"[OK] sitemap.txt сохранен: {output_path}")
        
        return content


class RobotsGenerator:
    """Генератор robots.txt"""
    
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip('/')
        self.rules = []
        self.sitemaps = []
    
    def add_rule(self, user_agent: str, allow: List[str] = None, 
                 disallow: List[str] = None):
        """Добавить правило"""
        self.rules.append({
            'user_agent': user_agent,
            'allow': allow or [],
            'disallow': disallow or [],
        })
    
    def add_sitemap(self, url: str):
        """Добавить sitemap"""
        self.sitemaps.append(url)
    
    def generate(self, output_path: str = None) -> str:
        """Генерация robots.txt"""
        lines = [
            f"# robots.txt for {self.base_url}",
            f"# Generated: {datetime.now().isoformat()}",
            ""
        ]
        
        for rule in self.rules:
            lines.append(f"User-agent: {rule['user_agent']}")
            
            for allow_path in rule['allow']:
                lines.append(f"Allow: {allow_path}")
            
            for disallow_path in rule['disallow']:
                lines.append(f"Disallow: {disallow_path}")
            
            lines.append("")
        
        # Sitemaps
        for sitemap_url in self.sitemaps:
            lines.append(f"Sitemap: {sitemap_url}")
        
        content = '\n'.join(lines)
        
        if output_path:
            Path(output_path).write_text(content, encoding='utf-8')
            print(f"[OK] robots.txt сохранен: {output_path}")
        
        return content
    
    def generate_default(self, output_path: str = None) -> str:
        """Генерация стандартного robots.txt для Битрикс"""
        self.add_rule('*', 
                     allow=['/'],
                     disallow=[
                         '/bitrix/',
                         '/upload/',
                         '/local/',
                         '/auth/',
                         '/personal/',
                         '/admin/',
                         '/*?print=',
                         '/*?print_course=',
                         '*&print=',
                         '*&print_course=',
                     ])
        
        self.add_rule('Yandex', allow=['/'], disallow=[
            '/bitrix/',
            '/upload/',
            '/local/',
        ])
        
        self.add_sitemap(f"{self.base_url}/sitemap.xml")
        
        return self.generate(output_path)


class SEOMigrationChecker:
    """Проверка SEO после миграции"""
    
    def __init__(self, migration_report_path: str):
        try:
            self.report = json.loads(Path(migration_report_path).read_text(encoding='utf-8'))
        except:
            self.report = []
    
    def check_all(self) -> Dict:
        """Проверить все страницы"""
        results = {
            'total_pages': len(self.report),
            'success_pages': 0,
            'failed_pages': 0,
            'seo_scores': [],
            'issues': [],
        }
        
        for page in self.report:
            if page.get('success'):
                results['success_pages'] += 1
                
                # SEO score
                seo_score = page.get('seo_score', 0)
                results['seo_scores'].append(seo_score)
                
                # Критические проблемы
                seo_data = page.get('seo', {})
                critical = seo_data.get('critical', [])
                if critical:
                    results['issues'].append({
                        'url': page.get('donor_url', ''),
                        'bitrix_path': page.get('bitrix_path', ''),
                        'issues': critical,
                    })
            else:
                results['failed_pages'] += 1
        
        # Средняя оценка
        if results['seo_scores']:
            results['avg_seo_score'] = sum(results['seo_scores']) / len(results['seo_scores'])
        else:
            results['avg_seo_score'] = 0
        
        return results
    
    def generate_report(self, output_path: str = None) -> str:
        """Сгенерировать отчет"""
        results = self.check_all()
        
        lines = [
            "=" * 60,
            "SEO MIGRATION REPORT",
            "=" * 60,
            f"Total pages: {results['total_pages']}",
            f"Success: {results['success_pages']}",
            f"Failed: {results['failed_pages']}",
            f"Average SEO Score: {results['avg_seo_score']:.1f}/100",
            "",
        ]
        
        if results['issues']:
            lines.append("CRITICAL ISSUES:")
            lines.append("-" * 60)
            
            for issue in results['issues']:
                lines.append(f"\nURL: {issue['url']}")
                lines.append(f"Bitrix: {issue['bitrix_path']}")
                lines.append("Issues:")
                for problem in issue['issues']:
                    lines.append(f"  - {problem}")
        
        content = '\n'.join(lines)
        
        if output_path:
            Path(output_path).write_text(content, encoding='utf-8')
            print(f"[OK] SEO report сохранен: {output_path}")
        
        return content


def main():
    """Пример использования"""
    from pathlib import Path
    
    # Пути
    ROOT = Path(r"C:\Users\konst\Проекты\site_audit\Потолки\artifacts\migration")
    REPORT_PATH = ROOT / "bitrix-ready" / "migration_report.json"
    OUTPUT_DIR = ROOT / "seo-output"
    
    print("=" * 60)
    print("SEO TOOLS FOR MIGRATION")
    print("=" * 60)
    
    # 1. Генерация 301-редиректов
    print("\n[1] Генерация 301-редиректов...")
    
    redirect_gen = RedirectGenerator(
        donor_base="https://k-potolki.ru",
        bitrix_base="https://k-potolki.intecwork1.ru"
    )
    
    # Пример редиректов
    redirect_gen.add_redirect("/", "/index.php")
    redirect_gen.add_redirect("/about", "/about/index.php")
    redirect_gen.add_redirect("/services", "/services/index.php")
    
    # Сохранить все форматы
    redirect_gen.save_all(OUTPUT_DIR / "redirects")
    
    # 2. Генерация sitemap.xml
    print("\n[2] Генерация sitemap.xml...")
    
    sitemap_gen = SitemapGenerator("https://k-potolki.intecwork1.ru")
    
    # Добавить из отчета миграции
    if REPORT_PATH.exists():
        sitemap_gen.add_urls_from_migration_report(str(REPORT_PATH))
    
    sitemap_gen.generate_xml(OUTPUT_DIR / "sitemap.xml")
    sitemap_gen.generate_txt(OUTPUT_DIR / "sitemap.txt")
    
    # 3. Генерация robots.txt
    print("\n[3] Генерация robots.txt...")
    
    robots_gen = RobotsGenerator("https://k-potolki.intecwork1.ru")
    robots_gen.generate_default(OUTPUT_DIR / "robots.txt")
    
    # 4. Проверка SEO после миграции
    print("\n[4] Проверка SEO...")
    
    if REPORT_PATH.exists():
        checker = SEOMigrationChecker(str(REPORT_PATH))
        checker.generate_report(OUTPUT_DIR / "seo_migration_report.txt")
        
        results = checker.check_all()
        print(f"\n  Pages: {results['success_pages']}/{results['total_pages']}")
        print(f"  Avg SEO Score: {results['avg_seo_score']:.1f}/100")
        print(f"  Issues: {len(results['issues'])}")
    else:
        print("  [WARN] Отчет миграции не найден")
    
    print("\n" + "=" * 60)
    print("[OK] SEO инструменты завершили работу")
    print("=" * 60)


if __name__ == "__main__":
    main()
