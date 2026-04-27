# SEO Migration Skill

**Skill Name:** `seo-site-migration`

**Version:** 1.0.0

**Description:** Complete SEO preservation during CMS migration (Drupal → Bitrix). Ensures zero SEO weight loss during site transfer.

---

## 🎯 Purpose

Preserve 100% of SEO value during website migration by extracting and transferring all SEO-critical elements from the source site.

---

## 📋 SEO Elements to Extract

### 1. **Meta Tags** (Critical)

```python
SEO_META_ELEMENTS = {
    # Basic meta tags
    'title': 'title',
    'description': 'meta[name="description"]',
    'keywords': 'meta[name="keywords"]',
    
    # Open Graph
    'og:title': 'meta[property="og:title"]',
    'og:description': 'meta[property="og:description"]',
    'og:image': 'meta[property="og:image"]',
    'og:url': 'meta[property="og:url"]',
    'og:type': 'meta[property="og:type"]',
    'og:site_name': 'meta[property="og:site_name"]',
    
    # Twitter Card
    'twitter:card': 'meta[name="twitter:card"]',
    'twitter:title': 'meta[name="twitter:title"]',
    'twitter:description': 'meta[name="twitter:description"]',
    'twitter:image': 'meta[name="twitter:image"]',
    
    # Canonical
    'canonical': 'link[rel="canonical"]',
    
    # Robots
    'robots': 'meta[name="robots"]',
    'googlebot': 'meta[name="googlebot"]',
    
    # Hreflang (for multi-language)
    'hreflang': 'link[rel="alternate"][hreflang]',
    
    # Verification
    'google-site-verification': 'meta[name="google-site-verification"]',
    'yandex-verification': 'meta[name="yandex-verification"]',
}
```

### 2. **Structured Data** (High Priority)

Extract all JSON-LD, Microdata, and RDFa:

```python
STRUCTURED_DATA_PATTERNS = [
    'script[type="application/ld+json"]',  # JSON-LD
    '[itemscope]',  # Microdata
    '[itemtype]',
    '[itemprop]',
]
```

**Common schemas to preserve:**
- Organization
- LocalBusiness
- Product
- Service
- BreadcrumbList
- FAQPage
- Review
- Article

### 3. **Heading Structure** (High Priority)

```python
HEADING_HIERARCHY = ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']
```

**Rules:**
- ✅ Only ONE H1 per page
- ✅ Hierarchical order (H1 → H2 → H3)
- ✅ Keywords in headings
- ✅ No skipped levels

### 4. **Internal Linking** (High Priority)

```python
INTERNAL_LINK_ELEMENTS = [
    'a[href^="/"]',  # Relative internal links
    'a[href^="https://k-potolki.ru"]',  # Absolute internal links
]
```

**Extract:**
- Anchor text
- Link URL
- Link position (nav, content, footer)
- Nofollow/dofollow attribute

### 5. **Image SEO** (Medium Priority)

```python
IMAGE_SEO_ATTRIBUTES = [
    'alt',           # Alternative text
    'title',         # Title attribute
    'loading',       # Lazy loading
    'width',         # Dimensions
    'height',        # Dimensions
    'srcset',        # Responsive images
    'sizes',         # Responsive sizes
]
```

### 6. **URL Structure** (Critical)

```python
URL_PATTERNS_TO_PRESERVE = [
    '/category/subcategory/page-name',  # Category structure
    '/page-name',                        # Simple pages
    '/?param=value',                     # Query parameters
]
```

**Create 301 redirect map:**
```
Old Drupal URL              → New Bitrix URL
/old-url                    → /new-url
/category/old               → /category/new
```

### 7. **Sitemap & Robots** (Critical)

```python
SITEMAP_ELEMENTS = {
    'xml_sitemap': '/sitemap.xml',
    'robots_txt': '/robots.txt',
    'html_sitemap': '/sitemap/',
}
```

### 8. **Page Speed Elements** (Medium Priority)

```python
SPEED_ELEMENTS = [
    'link[rel="preload"]',
    'link[rel="preconnect"]',
    'link[rel="dns-prefetch"]',
    'script[async]',
    'script[defer]',
    'noscript',  # Fallback content
]
```

---

## 🔧 Implementation

### Step 1: Extract SEO Data

```python
class SEOExtractor:
    """Extract all SEO elements from Drupal page"""
    
    def __init__(self, html: str, base_url: str):
        self.html = html
        self.base_url = base_url
        self.soup = BeautifulSoup(html, 'html.parser')
        self.seo_data = {}
    
    def extract_all(self) -> Dict:
        """Extract all SEO elements"""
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
        }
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
        
        return meta
    
    def extract_structured_data(self) -> List[Dict]:
        """Extract JSON-LD structured data"""
        structured = []
        
        # JSON-LD scripts
        json_ld_scripts = self.soup.find_all('script', type='application/ld+json')
        for script in json_ld_scripts:
            try:
                data = json.loads(script.string)
                structured.append(data)
            except:
                continue
        
        # Microdata
        microdata_items = self.soup.find_all(attrs={'itemscope': True})
        for item in microdata_items:
            structured.append({
                'type': 'microdata',
                'itemtype': item.get('itemtype', ''),
                'properties': self.extract_microdata_props(item)
            })
        
        return structured
    
    def extract_headings(self) -> List[Dict]:
        """Extract heading hierarchy"""
        headings = []
        
        for level in range(1, 7):
            for h in self.sopus.find_all(f'h{level}'):
                headings.append({
                    'level': level,
                    'text': h.get_text().strip(),
                    'class': h.get('class', []),
                    'id': h.get('id', ''),
                })
        
        # Sort by document order
        headings.sort(key=lambda x: x['text'] in self.html and self.html.index(x['text']))
        
        return headings
    
    def extract_internal_links(self) -> List[Dict]:
        """Extract internal links with anchor text"""
        links = []
        
        for a in self.soup.find_all('a', href=True):
            href = a['href']
            
            # Check if internal
            if href.startswith('/') or self.base_url in href:
                links.append({
                    'url': href,
                    'anchor': a.get_text().strip(),
                    'title': a.get('title', ''),
                    'rel': a.get('rel', []),
                    'nofollow': 'nofollow' in a.get('rel', []),
                })
        
        return links
    
    def extract_image_seo(self) -> List[Dict]:
        """Extract image SEO data"""
        images = []
        
        for img in self.soup.find_all('img'):
            images.append({
                'src': img.get('src', ''),
                'alt': img.get('alt', ''),
                'title': img.get('title', ''),
                'loading': img.get('loading', 'lazy'),
                'width': img.get('width', ''),
                'height': img.get('height', ''),
                'srcset': img.get('srcset', ''),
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
        
        for link in self.soup.find_all('link', rel='alternate', hreflang=True):
            hreflangs.append({
                'lang': link.get('hreflang', ''),
                'href': link.get('href', ''),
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
```

### Step 2: Validate SEO Data

```python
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
        
        # Broken internal links
        broken_links = [l for l in self.seo_data['internal_links'] if not l['url']]
        if broken_links:
            issues.append(f"BROKEN_LINKS: Found {len(broken_links)} broken internal links")
        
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
        
        if all(img['alt'] for img in self.seo_data['images']):
            score += 5  # All images have alt
        
        return max(0, min(100, score))
```

### Step 3: Generate Bitrix SEO Fields

```python
class BitrixSEOGenerator:
    """Generate Bitrix-compatible SEO fields"""
    
    def __init__(self, seo_data: Dict):
        self.seo_data = seo_data
    
    def generate_bitrix_fields(self) -> Dict:
        """Generate fields for Bitrix upload"""
        return {
            'TITLE': self.seo_data['meta'].get('title', ''),
            'DESCRIPTION': self.seo_data['meta'].get('description', ''),
            'KEYWORDS': self.seo_data['meta'].get('keywords', ''),
            
            # Bitrix-specific
            'PAGE_TITLE': self.seo_data['meta'].get('title', ''),
            'NAV_CHAIN': self.extract_breadcrumb(),
            
            # Open Graph for Bitrix
            'OG_TITLE': self.seo_data['meta'].get('open_graph', {}).get('og:title', ''),
            'OG_DESCRIPTION': self.seo_data['meta'].get('open_graph', {}).get('og:description', ''),
            'OG_IMAGE': self.seo_data['meta'].get('open_graph', {}).get('og:image', ''),
            
            # Structured data
            'SCHEMA_ORG': json.dumps(self.seo_data['structured_data'], ensure_ascii=False),
            
            # Canonical
            'CANONICAL': self.seo_data['canonical'],
            
            # Robots
            'ROBOTS': self.seo_data['robots'],
        }
    
    def generate_redirect_map(self, old_url: str, new_url: str) -> str:
        """Generate 301 redirect rule"""
        return f"Redirect 301 {old_url} {new_url}"
    
    def generate_sitemap_entry(self, url: str, lastmod: str = None) -> str:
        """Generate sitemap.xml entry"""
        return f"""
<url>
    <loc>{url}</loc>
    <lastmod>{lastmod or datetime.now().isoformat()}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.5</priority>
</url>
"""
    
    def extract_breadcrumb(self) -> str:
        """Extract breadcrumb from structured data or headings"""
        # Try to find BreadcrumbList schema
        for schema in self.seo_data['structured_data']:
            if schema.get('@type') == 'BreadcrumbList':
                items = schema.get('itemListElement', [])
                return ' > '.join([item.get('name', '') for item in items])
        
        # Fallback to URL path
        parsed = urlparse(self.seo_data['url'])
        path_parts = [p for p in parsed.path.split('/') if p]
        return ' > '.join([p.replace('-', ' ').title() for p in path_parts])
```

---

## 📊 SEO Migration Checklist

### Pre-Migration

- [ ] Extract all meta tags from source pages
- [ ] Export URL structure (old URLs)
- [ ] Backup sitemap.xml
- [ ] Backup robots.txt
- [ ] Document current rankings (top pages)
- [ ] Crawl site with Screaming Frog / Sitebulb
- [ ] Export all 301 redirects (if any exist)

### During Migration

- [ ] Preserve all title tags
- [ ] Preserve all meta descriptions
- [ ] Maintain heading hierarchy (H1-H6)
- [ ] Keep all internal links working
- [ ] Preserve image alt attributes
- [ ] Migrate structured data (JSON-LD)
- [ ] Maintain canonical URLs
- [ ] Keep hreflang tags (if multi-language)
- [ ] Preserve Open Graph tags
- [ ] Maintain Twitter Card tags

### Post-Migration

- [ ] Create 301 redirect map (old → new)
- [ ] Update sitemap.xml with new URLs
- [ ] Update robots.txt
- [ ] Submit new sitemap to Google Search Console
- [ ] Submit new sitemap to Yandex.Webmaster
- [ ] Check for 404 errors
- [ ] Verify structured data (Google Rich Results Test)
- [ ] Check page speed (PageSpeed Insights)
- [ ] Monitor rankings for 30 days
- [ ] Fix any crawl errors

---

## 🚀 Usage in Migration Script

```python
# In main migration script
from seo_migration_skill import SEOExtractor, SEOValidator, BitrixSEOGenerator

# Extract SEO data
extractor = SEOExtractor(html, donor_url)
seo_data = extractor.extract_all()

# Validate
validator = SEOValidator(seo_data)
validation = validator.validate_all()

print(f"SEO Score: {validation['score']}/100")
print(f"Critical Issues: {len(validation['critical'])}")
print(f"Warnings: {len(validation['warnings'])}")

# Generate Bitrix fields
generator = BitrixSEOGenerator(seo_data)
bitrix_fields = generator.generate_bitrix_fields()

# Add to page upload
form_data.update(bitrix_fields)
```

---

## 📈 Success Metrics

Track these metrics to ensure SEO preservation:

1. **Organic Traffic** (Google Analytics)
   - Should remain stable (+/- 5%)

2. **Keyword Rankings** (Ahrefs/Semrush)
   - Top 10 keywords should not drop

3. **Indexed Pages** (Google Search Console)
   - Should match pre-migration count

4. **Crawl Errors** (GSC)
   - Should be 0 after redirects

5. **Page Speed** (PageSpeed Insights)
   - Should not decrease significantly

---

## ⚠️ Critical Warnings

1. **NEVER** change URLs without 301 redirects
2. **NEVER** remove title/description tags
3. **NEVER** change URL structure without redirect map
4. **ALWAYS** test on staging first
5. **ALWAYS** backup before migration

---

**References:**
- [Google Site Migration Guide](https://developers.google.com/search/docs/advanced/migration/migration-basics)
- [Yandex Site Move](https://yandex.com/support/webmaster/site-move/site-move.html)
- [Moz Site Migration Guide](https://moz.com/blog/whiteboard-friday-site-migrations)
