# Cloudflare Pages deployment

The site is static. GitHub is the canonical source repository; Cloudflare Pages publishes the `public/` directory.

## 1. Create and push the dedicated GitHub repository

Create the repository using GitHub CLI from this project directory. The recommended repository name is `chitalu-industrial-research` and visibility is public because the landing page and approved research documents are intended for publication.

```bash
gh auth status

git init -b main
git add .
git commit -m "Initial Chitalu Research portal"
gh repo create chitalu-industrial-research \
  --public \
  --description "Industrial systems, engineering and applied research programme" \
  --source=. \
  --remote=origin \
  --push
```

The GitHub CLI creates the repository under the account currently authenticated by `gh`. Check that account before running the command. If the repository already exists, do not rerun `gh repo create`; add or verify the intended `origin` remote and push normally.

## 2. Create the Cloudflare Pages project

1. Open the Cloudflare dashboard.
2. Go to **Workers & Pages** and choose **Create application → Pages → Connect to Git** (wording may vary).
3. Authorise GitHub access to `chitalu-industrial-research`.
4. Select the `main` branch as the production branch.
5. Select **None** for the framework preset.
6. Leave the build command empty.
7. Set the build output directory to `public`.
8. Leave the root directory as `/`.
9. Save and deploy.

## 3. Expected settings

```text
Framework preset: None
Production branch: main
Build command: (blank)
Build output directory: public
Root directory: /
```

Cloudflare Pages will provide a `pages.dev` URL after the first successful deployment. A custom domain can be connected later, after the chosen domain and DNS are confirmed.

## 4. Publication workflow

- Use a branch for substantial website or research-document changes.
- Review the preview deployment before merging.
- Merge approved changes into `main` to publish them.
- Keep public research documents under `public/research/` only after they have been reviewed for confidentiality and publication readiness.
- Keep restricted field notes, raw operational logs, personal data, credentials, private network diagrams and unapproved evidence outside `public/` and outside the public Git repository.
- Tag meaningful research releases and preserve the commit reference associated with each published report.

## Official references

- https://developers.cloudflare.com/pages/get-started/git-integration/
- https://developers.cloudflare.com/pages/configuration/build-configuration/
