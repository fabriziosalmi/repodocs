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
- **WP-CLI Commands**: Full command-line interface

[Cut here. The rest is in the README at the source.]
