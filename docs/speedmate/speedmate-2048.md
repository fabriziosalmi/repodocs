# speedmate

A lightweight, zero-configuration WordPress performance plugin

- Source: https://github.com/fabriziosalmi/speedmate
- Site: https://fabriziosalmi.github.io/speedmate/
- Language: PHP
- License: MIT
- Topics: cache, caching, optimization, performance, web-performance, wordpress

WordPress performance plugin with static HTML caching, media optimization, and JavaScript deferral.

## Features

### Caching System
- **Static HTML Generation**: Full-page cache with intelligent purge on content updates
- **TTL & Expiration**: Configurable cache lifetime per content type (homepage, posts, pages)
- **URL Exclusion Patterns**: Wildcard-based cache exclusions for dynamic pages
- **Server Rule Automation**: Apache `.htaccess` rules generated automatically; Nginx configuration provided for manual setup
- **Cache Warming**: Configurable traffic-pattern analysis with scheduling options (hourly/twice-daily/daily)
- **Dynamic Fragment Support**: Cache entire pages while keeping user-specific content dynamic using `[speedmate_dynamic]` shortcode
- **Multisite Ready**: Per-site cache directories with network-level settings fallback

### Performance Modes
- **Safe Mode**: Production-ready optimizations including lazy-loading, automatic image dimensions, and GZIP compression
- **Beast Mode**: Aggressive JavaScript delay strategy that defers execution until first user interaction (click, scroll, or keypress)

### Optimizations
- **LCP Detection**: Identifies Largest Contentful Paint elements and injects preload hints
- **Critical CSS**: Stylesheet deferring with media print onload strategy
- **WebP Conversion**: Image conversion on upload with browser fallback via picture tags
- **Preload Hints**: DNS prefetch, preconnect, and resource prefetch
- **WooCommerce Support**: Dynamic fragments for cart/checkout, cached product pages
- **Selective Purging**: Cache invalidation on plugin/theme updates

### Management Tools
- **WP-CLI Commands**: Full command-line interface (`flush`, `warm`, `stats`, `gc`, `info`)
- **REST API**: Batch operations and cache management via REST endpoints
- **Import/Export**: JSON-based configuration backup and restore
- **Health Dashboard**: Real-time performance monitoring with traffic light indicators
- **Admin Bar Metrics**: Quick performance stats in WordPress admin bar

## Technical Requirements
- **Operating System**: Linux (Ubuntu, Debian, CentOS, Rocky Linux), macOS, or Windows with WSL
- **WordPress**: 6.0 or higher (6.4+ recommended)
- **PHP**: 7.4 or higher (8.1+ recommended)
- **Web Server**: Apache with mod_rewrite OR Nginx
- **Permissions**: Write access to `wp-content/` and `.htaccess` (Apache)

## Installation

### Development Installation

```bash
cd wp-content/plugins
git clone https://github.com/fabriziosalmi/speedmate.git
```

Then activate via WordPress admin panel and select your performance mode.

### Production Installation
1. Download the latest release ZIP from [GitHub Releases](https://github.com/fabriziosalmi/speedmate/releases)
2. Navigate to WordPress Admin → Plugins → Add New → Upload Plugin
3. Upload the ZIP file and activate
4. Configure your preferred mode in SpeedMate settings

## Configuration

### Performance Modes

**Safe Mode**:
- Static HTML caching
- Image lazy-loading with dimension injection
- GZIP compression
- LCP preloading

**Beast Mode**:
- All Safe Mode features
- JavaScript execution delay until user interaction
- Configurable script whitelist/blacklist
- Preview mode for testing

### Beast Mode Configuration
The Beast Mode panel allows you to:
- **Whitelist**: Scripts that should execute immediately (e.g., `jquery-core`, `critical-analytics`)
- **Blacklist**: Scripts to forcibly delay (overrides automatic detection)
- **Preview Mode**: Test Beast Mode as logged-in admin without affecting visitors

### Dynamic Content Handling
For user-specific or frequently-changing content within cached pages:

```php
[speedmate_dynamic]
<?php echo get_current_user_name(); ?>
[/speedmate_dynamic]
```

Dynamic fragments are rendered on every request while the surrounding page remains cached.

### Security Hardening (Optional)
Advanced security features available in settings:

- **Structured JSON Logging**: Machine-readable logs for SIEM integration
- **CSP Nonce Injection**: Automatic Content Security Policy nonces for inline scripts
- **REST API Protection**: Rate limiting (default: 60 requests/minute) and idempotency keys for state-changing operations

## Cache Management

### Manual Cache Clearing
- Admin bar: Click "Flush SpeedMate Cache"
- Settings page: "Clear All Cache" button
- WP-CLI: `wp speedmate flush`
- REST API: POST to `/wp-json/speedmate/v1/cache/flush`

### Automatic Cache Purging
Cache is automatically invalidated when:
- Posts or pages are published, updated, or deleted
- Plugins or themes are activated, deactivated, or updated
- SpeedMate settings are modified
- Manual purge is triggered

## Development Setup

### Docker Stack
Start a full WordPress development environment:

```bash
./scripts/stack-up.sh
```

This provisions WordPress, MySQL, and phpMyAdmin.

### Test Execution
Run the complete test suite:

```bash
./scripts/run-tests.sh
```

This executes PHPUnit integration tests (WordPress test framework) and Playwright end-to-end browser tests.

Individual test suites:

```bash
# PHPUnit only
composer test

# Playwright E2E only
cd tests/e2e && npm test
```

### Code Quality
Static analysis and coding standards:

```bash
composer install
composer phpcs      # PHP_CodeSniffer against WordPress standards
composer phpstan    # Static analysis at level 8
```

### Git Hooks
Enable automatic testing before push:

```bash
git config core.hooksPath .githooks
```

The pre-push hook runs PHPUnit and blocks the push if tests fail.

## Architecture

### File Structure
- `speedmate.php` - Plugin bootstrap
- `includes/Plugin.php` - Container wiring and lifecycle
- `includes/Cache/` - Caching engine: `StaticCache`, `CacheStorage`, `CachePolicy`, `CacheRules`, `CacheTTLManager`, `CacheMetadata`, `DynamicFragments`, `TrafficWarmer`
- `includes/Perf/` - Optimizations: `BeastMode`, `AutoLCP`, `CriticalCSS`, `PreloadHints`
- `includes/Media/` - `MediaOptimizer`, `WebPConverter`
- `includes/Admin/` - Settings UI, admin bar, health widget, import/export
- `includes/API/` - REST endpoints
- `includes/CLI/` - WP-CLI commands
- `includes/Utils/` - Shared services: filesystem, logging, migrations, garbage collection, CSP nonces

### Caching
1. `template_redirect` hook intercepts requests
2. Cache key: the site host and the request path, nothing else
3. Cached HTML served with `X-SpeedMate-Cache: HIT` header
4. Output buffering captures HTML on miss
5. Files stored in `wp-content/cache/speedmate/<host>/<path>/index.html` with configurable TTL

#### What is not cached

The cache key is the path, so anything that would need a second variant of the
same page is excluded from caching entirely rather than stored separately:

- **Logged-in users.** Not a variant of the key: `is_cacheable()` returns false
  for any authenticated request, so logged-in visitors always get a fresh page.
- **Anything but GET**, and admin, feed, trackback, preview and search requests.
- **Any request carrying a query string.** This one is worth reading twice: the
  check is on the presence of a query string, not on its contents. A visitor
  arriving with `?utm_source=newsletter`, `?fbclid=...` or `?gclid=...` is served
  an uncached page, and nothing is written to the cache for it. On a site whose
  traffic comes from newsletters, ads or social links, that is a large share of
  the visits that reach an uncached page. The single exception is the warming
  request, whose query string must be exactly `speedmate_warm=1`.
- **Paths containing anything outside `a-z A-Z 0-9 / - _`.** The cache path is a
  filesystem path, so it is validated strictly. A permalink with an accented or
  non-Latin character never produces a cache path and is therefore never cached.
  Percent-encoded forms do not help: `%` is not in the allowed set either.

[Cut here. The rest is in the README at the source.]
