---
name: mpa-wordpress
description: "WordPress release changes through 7.1 and checks that are easy to miss. Use for any work on WordPress plugins, themes, blocks, REST routes, abilities, $wpdb queries, wp-config.php, hardening, or a core upgrade."
---

# WordPress

Current to WordPress 7.1.5. The entries are the changes that are easy to miss, not the full release notes: for a change they do not mention, and for anything newer than 7.1.5, read the release notes (https://wordpress.org/news/category/releases/) before relying on this file.

## Plugins, themes, and APIs

- Require an explicit `permission_callback` (`current_user_can(...)`, or intentional `__return_true` for public routes) plus argument validation and sanitization (`validate_callback`, `sanitize_callback`) on every `register_rest_route()`.
- On 6.9+, give every `wp_register_ability()` a capability-checking `permission_callback` (or intentional `__return_true` for an ability anyone may run) and an `input_schema` for any input. Set `meta.show_in_rest` (or, on 7.1+, `meta.public`, which also turns on `show_in_rest` by default and marks the ability for MCP and agent clients) only on purpose.
- Parameterize all custom SQL via `$wpdb->prepare()`: use `%i` for dynamic identifiers on WordPress 6.2+ (still allowlisting user-influenced names) and `$wpdb->esc_like()` for `LIKE` clauses.
- Reject `unserialize()` and `maybe_unserialize()` on untrusted data to prevent PHP object injection; decode JSON instead.

## Site and server hardening

- Require 7.1.5, or the newest release of an older branch: branches from 4.7 on receive the security fixes as backports, and a site below the newest release of its branch needs that update first. Fixed after 7.1: template resolution that lets an unauthenticated visitor include a local PHP file (7.1.2, CVE-2026-87902); code execution during the upgrade window and stored XSS in blocks and the Interactivity API (7.1.4); unauthenticated privilege escalation through Template Part block attributes, SQL injection in `WP_Meta_Query` and in Customizer previews, and stored XSS through shortcode attributes in comments (7.1.5).
- Protect `wp-config.php`: place it above the web root where supported or block HTTP access at the web server, restrict permissions (`440` with the web server's group, or `400` when PHP runs as the file's owner), set unique salts, set `WP_DEBUG_DISPLAY = false`, and avoid `WP_DEBUG_LOG = true` writing to `/wp-content/debug.log` unless relocated outside the web root or blocked at the web server.
- Set `DISALLOW_FILE_EDIT = true`. When setting `DISALLOW_FILE_MODS = true` on immutable or CI deploys, note that it also stops automatic core and security updates, so a deploy-side update pipeline is required.
- Enforce least-privilege ownership and permissions (`755` directories, `644` files, code owned by the deploy user rather than the web server daemon).
