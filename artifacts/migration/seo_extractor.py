"""
SEO Extraction Module for Drupal → Bitrix Migration
Extracts all SEO-critical data from source pages
"""

import re
import json
from typing import Dict, List, Optional
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup


class SEOExtractor:
    """Extract all SEO elements from Drupal page"""
    
    def __init__(self, html: str, base_url: str):
        self.html = html
        self.base_url = base_url.rstrip('/')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.seo_data = {}
    
    def extract_all(self) -> Dict:
        """Extract all SEO elements"""
        print("\n[SEO] Извлечение SEO-данных...")
        
        self.seo_data = {
            'meta': self.extract_meta_tags(),
            'structured_data': self.extract_structured_data(),
            'headings': self.extract_headings(),
            'internal_links': self.extract_internal_links(),
            'images': self.extract_image_seo(),
            'canonical': self.extract_canonical(),
            'robots': self.extract_robots(),
            'hreflang': self.extract_hreflang(),
            'url': self.extract_url(),
            'breadcrumbs': self.extract_breadcrumbs(),
        }
        
        print(f"  [OK] Meta: {self.seo_data['meta'].get('title', 'N/A')[:50]}")
        print(f"  [OK] Headings: {len(self.seo_data['headings'])}")
        print(f"  [OK] Images: {len(self.seo_data['images'])}")
        print(f"  [OK] Internal links: {len(self.seo_data['internal_links'])}")
        print(f"  [OK] Structured data: {len(self.seo_data['structured_data'])} schemas")
        
        return self.seo_data
    
    def extract_meta_tags(self) -> Dict:
        """Extract all meta tags"""
        meta = {}
        
        # Title
        title = self.soup.find('title')
        meta['title'] = title.get_text().strip() if title else ''
        
        # Description
        desc = self.soup.find('meta', attrs={'name': 'description'})
        meta['description'] = desc.get('content', '') if desc else ''
        
        # Keywords
        keywords = self.soup.find('meta', attrs={'name': 'keywords'})
        meta['keywords'] = keywords.get('content', '') if keywords else ''
        
        # Author
        author = self.soup.find('meta', attrs={'name': 'author'})
        meta['author'] = author.get('content', '') if author else ''
        
        # Open Graph
        og_tags = self.soup.find_all('meta', attrs={'property': re.compile(r'^og:')})
        meta['open_graph'] = {}
        for tag in og_tags:
            prop = tag.get('property', '')
            meta['open_graph'][prop] = tag.get('content', '')
        
        # Twitter Card
        twitter_tags = self.soup.find_all('meta', attrs={'name': re.compile(r'^twitter:')})
        meta['twitter'] = {}
        for tag in twitter_tags:
            name = tag.get('name', '')
            meta['twitter'][name] = tag.get('content', '')
        
        # Robots
        robots = self.soup.find('meta', attrs={'name': 'robots'})
        meta['robots'] = robots.get('content', '') if robots else 'index, follow'
        
        # Googlebot
        googlebot = self.soup.find('meta', attrs={'name': 'googlebot'})
        meta['googlebot'] = googlebot.get('content', '') if googlebot else ''
        
        # Viewport
        viewport = self.soup.find('meta', attrs={'name': 'viewport'})
        meta['viewport'] = viewport.get('content', '') if viewport else ''
        
        # Charset
        charset = self.soup.find('meta', attrs={'charset': True})
        meta['charset'] = charset.get('charset', 'utf-8') if charset else 'utf-8'
        
        return meta
    
    def extract_structured_data(self) -> List[Dict]:
        """Extract JSON-LD and Microdata structured data"""
        structured = []
        
        # JSON-LD scripts
        json_ld_scripts = self.soup.find_all('script', type='application/ld+json')
        for script in json_ld_scripts:
            if script.string:
                try:
                    data = json.loads(script.string.strip())
                    structured.append({
                        'type': 'json-ld',
                        'data': data
                    })
                except json.JSONDecodeError as e:
                    print(f"  [WARN] Invalid JSON-LD: {e}")
        
        # Microdata
        microdata_items = self.soup.find_all(attrs={'itemscope': True})
        for item in microdata_items:
            itemtype = item.get('itemtype', '')
            if itemtype:
                structured.append({
                    'type': 'microdata',
                    'itemtype': itemtype,
                    'properties': self.extract_microdata_props(item)
                })
        
        return structured
    
    def extract_microdata_props(self, element) -> Dict:
        """Extract microdata properties from element"""
        props = {}
        for prop in element.find_all(attrs={'itemprop': True}):
            prop_name = prop.get('itemprop', '')
            prop_value = prop.get('content') or prop.get_text().strip()
            if prop_name:
                props[prop_name] = prop_value
        return props
    
    def extract_headings(self) -> List[Dict]:
        """Extract heading hierarchy with document order"""
        headings = []
        
        # Find all headings
        all_headings = []
        for level in range(1, 7):
            for h in self.soup.find_all(f'h{level}'):
                # Get position in HTML
                pos = self.html.find(h.get_text().strip())
                all_headings.append({
                    'element': h,
                    'level': level,
                    'pos': pos
                })
        
        # Sort by document order
        all_headings.sort(key=lambda x: x['pos'])
        
        # Extract data
        for item in all_headings:
            h = item['element']
            headings.append({
                'level': item['level'],
                'text': h.get_text().strip(),
                'class': h.get('class', []),
                'id': h.get('id', ''),
            })
        
        return headings
    
    def extract_internal_links(self) -> List[Dict]:
        """Extract internal links with anchor text"""
        links = []
        
        for a in self.soup.find_all('a', href=True):
            href = a['href']
            
            # Normalize URL
            if href.startswith('//'):
                href = 'https:' + href
            elif href.startswith('/'):
                href = urljoin(self.base_url, href)
            
            # Check if internal
            if self.base_url in href or href.startswith('/'):
                links.append({
                    'url': href,
                    'anchor': a.get_text().strip(),
                    'title': a.get('title', ''),
                    'rel': a.get('rel', []),
                    'nofollow': 'nofollow' in a.get('rel', []),
                    'class': a.get('class', []),
                })
        
        return links
    
    def extract_image_seo(self) -> List[Dict]:
        """Extract image SEO data"""
        images = []
        
        for img in self.soup.find_all('img'):
            src = img.get('src') or img.get('data-src') or img.get('data-lazy-src')
            
            # Skip data URIs
            if src and src.startswith('data:'):
                continue
            
            images.append({
                'src': src,
                'alt': img.get('alt', ''),
                'title': img.get('title', ''),
                'loading': img.get('loading', 'lazy'),
                'width': img.get('width', ''),
                'height': img.get('height', ''),
                'srcset': img.get('srcset', ''),
                'sizes': img.get('sizes', ''),
                'class': img.get('class', []),
            })
        
        return images
    
    def extract_canonical(self) -> str:
        """Extract canonical URL"""
        canonical = self.soup.find('link', rel='canonical')
        return canonical.get('href', '') if canonical else ''
    
    def extract_robots(self) -> str:
        """Extract robots meta"""
        robots = self.soup.find('meta', attrs={'name': 'robots'})
        return robots.get('content', 'index, follow') if robots else 'index, follow'
    
    def extract_hreflang(self) -> List[Dict]:
        """Extract hreflang tags"""
        hreflangs = []
        
        for link in self.soup.find_all('link', rel='alternate'):
            hreflang = link.get('hreflang')
            href = link.get('href')
            if hreflang and href:
                hreflangs.append({
                    'lang': hreflang,
                    'href': href,
                })
        
        return hreflangs
    
    def extract_url(self) -> str:
        """Extract current page URL"""
        # Try canonical first
        canonical = self.extract_canonical()
        if canonical:
            return canonical
        
        # Try og:url
        og_url = self.soup.find('meta', property='og:url')
        if og_url:
            return og_url.get('content', '')
        
        # Fallback to base_url
        return self.base_url
    
    def extract_breadcrumbs(self) -> List[Dict]:
        """Extract breadcrumb navigation"""
        breadcrumbs = []
        
        # Try JSON-LD BreadcrumbList
        for schema in self.extract_structured_data():
            if schema['type'] == 'json-ld':
                data = schema['data']
                if isinstance(data, dict) and data.get('@type') == 'BreadcrumbList':
                    for item in data.get('itemListElement', []):
                        breadcrumbs.append({
                            'position': item.get('position', 0),
                            'name': item.get('name', ''),
                            'url': item.get('item', {}).get('@id', '') if isinstance(item.get('item'), dict) else item.get('item', ''),
                        })
                    break
        
        # Try microdata breadcrumbs
        if not breadcrumbs:
            breadcrumb_items = self.soup.find_all(attrs={'itemtype': re.compile(r'BreadcrumbList')})
            for bc in breadcrumb_items:
                for item in bc.find_all(attrs={'itemtype': re.compile(r'ListItem')}):
                    pos = item.find(attrs={'itemprop': 'position'})
                    name = item.find(attrs={'itemprop': 'name'})
                    url = item.find(attrs={'itemprop': 'url'})
                    
                    breadcrumbs.append({
                        'position': int(pos.get('content', 0)) if pos else 0,
                        'name': name.get('content', '') if name else '',
                        'url': url.get('href', '') if url else '',
                    })
        
        # Try HTML breadcrumbs by class/id
        if not breadcrumbs:
            bc_containers = self.soup.find_all(class_=re.compile(r'breadcrumb', re.I))
            if not bc_containers:
                bc_containers = self.soup.find_all(id=re.compile(r'breadcrumb', re.I))
            
            for bc in bc_containers:
                for li in bc.find_all(['li', 'span', 'a']):
                    breadcrumbs.append({
                        'name': li.get_text().strip(),
                        'url': li.get('href', '') if li.name == 'a' else '',
                    })
        
        return breadcrumbs


class SEOValidator:
    """Validate extracted SEO data for completeness"""
    
    def __init__(self, seo_data: Dict):
        self.seo_data = seo_data
        self.issues = []
        self.warnings = []
    
    def validate_all(self) -> Dict:
        """Run all validations"""
        return {
            'critical': self.check_critical(),
            'warnings': self.check_warnings(),
            'score': self.calculate_score(),
        }
    
    def check_critical(self) -> List[str]:
        """Check critical SEO issues"""
        issues = []
        
        # No title
        if not self.seo_data['meta'].get('title'):
            issues.append("MISSING_TITLE: Page has no title tag")
        
        # No description
        if not self.seo_data['meta'].get('description'):
            issues.append("MISSING_DESCRIPTION: Page has no meta description")
        
        # Multiple H1
        h1_count = sum(1 for h in self.seo_data['headings'] if h['level'] == 1)
        if h1_count > 1:
            issues.append(f"MULTIPLE_H1: Found {h1_count} H1 tags (should be 1)")
        elif h1_count == 0:
            issues.append("MISSING_H1: Page has no H1 tag")
        
        # No canonical
        if not self.seo_data['canonical']:
            issues.append("MISSING_CANONICAL: No canonical URL specified")
        
        # Images without alt
        no_alt = [img for img in self.seo_data['images'] if not img['alt']]
        if no_alt:
            issues.append(f"MISSING_ALT: {len(no_alt)} images without alt text")
        
        return issues
    
    def check_warnings(self) -> List[str]:
        """Check SEO warnings"""
        warnings = []
        
        # Title too long/short
        title_len = len(self.seo_data['meta'].get('title', ''))
        if title_len < 30:
            warnings.append(f"TITLE_TOO_SHORT: Title is {title_len} chars (recommended 30-60)")
        elif title_len > 60:
            warnings.append(f"TITLE_TOO_LONG: Title is {title_len} chars (recommended 30-60)")
        
        # Description too long/short
        desc_len = len(self.seo_data['meta'].get('description', ''))
        if desc_len < 120:
            warnings.append(f"DESCRIPTION_TOO_SHORT: {desc_len} chars (recommended 120-160)")
        elif desc_len > 160:
            warnings.append(f"DESCRIPTION_TOO_LONG: {desc_len} chars (recommended 120-160)")
        
        # Skipped heading levels
        levels = [h['level'] for h in self.seo_data['headings']]
        for i in range(len(levels) - 1):
            if levels[i+1] - levels[i] > 1:
                warnings.append(f"SKIPPED_HEADING: Jump from H{levels[i]} to H{levels[i+1]}")
        
        return warnings
    
    def calculate_score(self) -> int:
        """Calculate SEO score (0-100)"""
        score = 100
        
        # Critical issues (-10 each)
        score -= len(self.check_critical()) * 10
        
        # Warnings (-2 each)
        score -= len(self.check_warnings()) * 2
        
        # Bonuses
        if self.seo_data['structured_data']:
            score += 5  # Has structured data
        
        if self.seo_data['canonical']:
            score += 5  # Has canonical
        
        if self.seo_data['breadcrumbs']:
            score += 5  # Has breadcrumbs
        
        if all(img['alt'] for img in self.seo_data['images']):
            score += 5  # All images have alt
        
        if self.seo_data['meta'].get('open_graph'):
            score += 3  # Has Open Graph
        
        if self.seo_data['meta'].get('twitter'):
            score += 3  # Has Twitter Card
        
        return max(0, min(100, score))


class BitrixSEOGenerator:
    """Generate Bitrix-compatible SEO fields"""
    
    def __init__(self, seo_data: Dict):
        self.seo_data = seo_data
    
    def generate_bitrix_fields(self) -> Dict:
        """Generate fields for Bitrix upload"""
        meta = self.seo_data['meta']
        
        fields = {
            # Basic SEO
            'TITLE': meta.get('title', ''),
            'DESCRIPTION': meta.get('description', ''),
            'KEYWORDS': meta.get('keywords', ''),
            
            # Bitrix-specific
            'PAGE_TITLE': meta.get('title', ''),
            'NAV_CHAIN': self.extract_breadcrumb_string(),
            
            # Open Graph for Bitrix
            'OG_TITLE': meta.get('open_graph', {}).get('og:title', ''),
            'OG_DESCRIPTION': meta.get('open_graph', {}).get('og:description', ''),
            'OG_IMAGE': meta.get('open_graph', {}).get('og:image', ''),
            
            # Canonical
            'CANONICAL_URL': self.seo_data['canonical'],
            
            # Robots
            'ROBOTS': self.seo_data['robots'],
            
            # Structured data (for custom component)
            'SCHEMA_ORG_JSON': json.dumps(
                self.seo_data['structured_data'], 
                ensure_ascii=False,
                indent=2
            ),
        }
        
        return fields
    
    def extract_breadcrumb_string(self) -> str:
        """Extract breadcrumb as string for Bitrix NAV_CHAIN"""
        breadcrumbs = self.seo_data['breadcrumbs']
        
        if breadcrumbs:
            return ' > '.join([bc.get('name', '') for bc in breadcrumbs])
        
        # Fallback to URL path
        parsed = urlparse(self.seo_data['url'])
        path_parts = [p for p in parsed.path.split('/') if p]
        return ' > '.join([p.replace('-', ' ').title() for p in path_parts])
    
    def generate_redirect_rule(self, old_url: str, new_url: str) -> str:
        """Generate 301 redirect rule for .htaccess or Nginx"""
        return f"Redirect 301 {old_url} {new_url}"
    
    def generate_sitemap_entry(self, lastmod: str = None, changefreq: str = 'weekly', priority: float = 0.5) -> str:
        """Generate sitemap.xml entry"""
        url = self.seo_data['url']
        
        return f"""  <url>
    <loc>{url}</loc>
    <lastmod>{lastmod or ''}</lastmod>
    <changefreq>{changefreq}</changefreq>
    <priority>{priority}</priority>
  </url>
"""


def extract_seo_from_html(html: str, url: str) -> Dict:
    """
    Main function to extract SEO data from HTML
    
    Usage:
        seo_data = extract_seo_from_html(html_content, page_url)
        print(f"SEO Score: {seo_data['validation']['score']}/100")
    """
    # Extract
    extractor = SEOExtractor(html, url)
    seo_data = extractor.extract_all()
    
    # Validate
    validator = SEOValidator(seo_data)
    validation = validator.validate_all()
    seo_data['validation'] = validation
    
    # Generate Bitrix fields
    generator = BitrixSEOGenerator(seo_data)
    seo_data['bitrix_fields'] = generator.generate_bitrix_fields()
    
    return seo_data
