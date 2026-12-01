BLOG: 20 articles
- Content: blog_posts_1..4.py (+ blog_extra.py, blog_extra2.py), registry: blog_data.py
- Images: blog_images/*.webp (build_site.py inhe /assets/blog/ me copy karta hai)
- Naya article: blog_posts_4.py me mk(...) entry jodo, image blog_images/<slug>.webp me daalo, phir: python3 build_site.py
- Purane 3 posts hata diye gaye; unke URL 301 se naye articles par jaate hain (OLD_POST_REDIRECT in blog_data.py, _redirects me bhi)
- Output folder: autenflo-site/  (project root, build seedha wahin likhta hai)
- Categories: blog_categories.py me POST_CATEGORY (post -> category) aur POST_RELATED (post -> product, solution). Naye post ke liye dono me entry jodo; sirf wahi categories ban-ti hain jinme post hai.
- Phase 10B: blog_cleanup_p10.py blog_data.py se chalta hai (titles, regional wording, fixed-price lines). Source blog_posts_*.py nahi badle. Naya article jodte waqt shehar ya state title me mat rakho; META/OVERRIDE sirf purane posts ke liye hain.
