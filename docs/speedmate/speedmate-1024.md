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

[Cut here. The rest is in the README at the source.]
