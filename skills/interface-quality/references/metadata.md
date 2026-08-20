# Metadata Rules

Use this reference when shipping pages, marketing routes, content pages, shareable links, or public app screens.

## Workflow

1. Identify the page's existing metadata pattern.
2. Fix critical duplication and indexing mistakes first.
3. Ensure title, description, canonical URL, and `og:url` agree.
4. Keep metadata deterministic and stable.
5. Keep changes scoped to metadata unless the user asks for broader SEO work.

## Required Basics

- Every public page has a readable title.
- Shareable/searchable pages have a useful plain-text meta description.
- Canonical URLs point at the preferred URL.
- `noindex` is used only for private, duplicate, preview, staging, or non-public pages.
- Robots metadata matches actual access intent.

## Social Cards

- Shareable pages set Open Graph title, description, image, and URL.
- Open Graph and Twitter images use absolute URLs.
- Images have stable dimensions and aspect ratio.
- `og:url` matches canonical.
- `twitter:card` is set appropriately, usually `summary_large_image`.

## Icons And App Metadata

- Include at least one browser favicon.
- Include Apple touch icon when relevant.
- Validate manifest when used.
- Set `theme-color` intentionally.
- Use stable, cacheable icon paths.

## Structured Data

- Add JSON-LD only when it maps to real rendered page content.
- Do not invent ratings, reviews, prices, or organization details.
- Keep JSON-LD valid and escaped.
- Prefer one structured data block per page unless the page genuinely needs more.

## Localization

- Set `html lang` correctly.
- Set `og:locale` when localized content exists.
- Add hreflang alternates only for real pages.
- Localized pages canonicalize per locale.
