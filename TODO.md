# Bug Fixes TODO

## Errors Found

1. **ProductListing.jsx** — Verified clean, no duplicate `<img>` or stray tags in current version
2. **client/src/api.js** — Port mismatch: hardcoded `5000` instead of `5001` ✅ FIXED
3. **client/package.json** — Missing `axios` dependency ✅ FIXED
4. **client/src/App.js** — Static `orderId` causes duplicate order IDs across multiple orders ✅ FIXED

## Fix Steps

- [x] Fix 1: ProductListing.jsx verified clean — no duplicate `<img>` or stray tags
- [x] Fix 2: Updated api.js baseURL to port `5001` to match server
- [x] Fix 3: Added `axios` to client/package.json dependencies
- [x] Fix 4: Generate unique `orderId` per order in App.js using `Date.now() + Math.random()`
