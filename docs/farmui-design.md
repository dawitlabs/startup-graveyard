# FarmUI-first design pass

Upstream apps/www/app/layout.tsx uses Geist Sans and Mono, plus other fonts. This pass uses the actual Geist package and upstream Navbar/Navbar.tsx conventions (floating blurred rounded navigation, zinc colors, compact text, Lucide chevrons). Navigation is adapted, not a verbatim import, because upstream depends on FarmUI authentication and marketing. Existing upstream RetroGrid and Marquee retained. Dark default matches upstream. Other fonts and full component registry not imported. CI and visual review pending.
