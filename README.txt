autenflo deploy folder (generated). Do not edit by hand.
Rebuild: cd generator && python3 build_site.py
Checks: python3 docs/tools/check_site.py --phase 11
Hosting: _redirects for Netlify or Cloudflare Pages (410 lines are Netlify only); .htaccess for Apache.
After deploying, submit sitemap.xml in Google Search Console.
Before going live: fill the [ ] placeholders in Terms and get Privacy and Terms reviewed by a lawyer.
