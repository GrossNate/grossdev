FROM python:3.13-slim AS social-cards

WORKDIR /site

COPY requirements-social-cards.txt .
RUN pip install --no-cache-dir -r requirements-social-cards.txt

COPY scripts/generate_social_cards.py scripts/generate_social_cards.py
COPY content/blog content/blog
COPY content/portfolio content/portfolio
COPY assets/fonts/NunitoSans.ttf assets/fonts/NunitoSans.ttf

RUN python scripts/generate_social_cards.py \
  --content-dir content/blog \
  --font assets/fonts/NunitoSans.ttf

RUN python scripts/generate_social_cards.py \
  --content-dir content/portfolio \
  --font assets/fonts/NunitoSans.ttf


FROM --platform=$BUILDPLATFORM ghcr.io/getzola/zola:v0.23.6 AS source

WORKDIR /site
COPY . .

COPY --from=social-cards /site/content/blog /site/content/blog
COPY --from=social-cards /site/content/portfolio /site/content/portfolio


# Build the production site using zola.toml's base_url.
FROM source AS production-build

RUN ["/zola", "build"]


# Build a local preview with URLs pointing to localhost.
FROM source AS local-build

RUN ["/zola", "build", "--base-url", "http://localhost:8080"]


# Shared nginx configuration.
FROM nginx:stable-alpine AS runtime

COPY nginx/default.conf /etc/nginx/conf.d/default.conf

EXPOSE 80


# Select this target explicitly for local testing.
FROM runtime AS local

COPY --from=local-build /site/public/ /usr/share/nginx/html/


# The final stage is the default, so CI builds production.
FROM runtime AS production

COPY --from=production-build /site/public/ /usr/share/nginx/html/
