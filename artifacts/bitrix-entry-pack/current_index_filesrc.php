<?
require($_SERVER["DOCUMENT_ROOT"]."/bitrix/header.php");
$APPLICATION->SetTitle("");
?><style>@import url("https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap");

:root {
  --bg: #f4f4f4;
  --card: #ffffff;
  --text: #111111;
  --line: #d9d9d9;
  --red-a: #ff1818;
  --red-b: #cf0100;
  --radius: 18px;
  --shadow-soft: 0 4px 12px rgb(0 0 0 / 12%);
  --content-gutter: 20px;
  --section-gap: 60px;
  --card-padding-sm: 12px;
  --card-padding-md: 18px;
  --surface-inset: clamp(20px, 2.8vw, 44px);
  --panel-inset: clamp(20px, 2.4vw, 40px);
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: Inter, sans-serif;
  overflow-x: hidden;
}

/* Bitrix: keep only injected home layout block */
body.public.intec-adaptive > .notification,
.intec-template-layout > .intec-template-layout-header,
.intec-template-layout > .intec-template-layout-footer,
.intec-template-layout-content > .container-1425 > :not(.container-8592) {
  display: none !important;
}

#myReviews__close-container,
.fixed-social-widgets,
#stickyNav {
  display: none !important;
}

.intec-template-layout-page,
.intec-template-layout-page-wrapper,
.intec-template-layout-content,
.intec-template-layout-content > .container-1425,
.intec-template-layout-content > .container-1425 > .container-8592 {
  margin: 0 !important;
  padding: 0 !important;
  width: 100% !important;
  max-width: none !important;
}

.container-8592 {
  width: 100vw !important;
  max-width: none !important;
  margin: 0 !important;
  margin-left: calc(50% - 50vw) !important;
  margin-right: calc(50% - 50vw) !important;
  padding: 0 !important;
}

/* Bitrix typography overrides inside injected homepage */
.container-8592 h1,
.container-8592 h2,
.container-8592 h3,
.container-8592 h4 {
  text-transform: none !important;
  letter-spacing: normal !important;
}

.container-8592 .hero {
  overflow: visible !important;
  border: 0 !important;
  border-radius: 0 !important;
  box-shadow: none !important;
  background: transparent !important;
}

.container-8592 .hero-left h1 {
  text-align: left !important;
}

a {
  color: inherit;
  text-decoration: none;
}

img {
  display: block;
  width: 100%;
}

.container {
  width: 100%;
  max-width: none;
  margin: 0;
  padding-inline: var(--surface-inset);
}

.section {
  margin: var(--section-gap) auto 0;
}

h1,
h2,
h3,
h4,
p {
  margin: 0;
}

h1 {
  max-width: 707px;
  font-size: clamp(34px, 4vw, 45px);
  font-weight: 700;
  line-height: 1.2;
}

h2 {
  margin-bottom: 32px;
  text-align: center;
  font-size: clamp(30px, 3vw, 42px);
  font-weight: 700;
  line-height: 1.2;
}

.btn {
  border: 0;
  color: #fff;
  background: linear-gradient(180deg, var(--red-a) 0%, #fe1900 52%, var(--red-b) 100%);
  box-shadow: inset 0 -10px 16px rgb(0 0 0 / 10%);
  border-radius: 23px;
  font-size: 24px;
  font-weight: 700;
  cursor: pointer;
}

.btn-small {
  padding: 10px 22px;
  border-radius: 9px;
  font-size: 18px;
}

.btn-wide {
  width: 100%;
  padding: 13px 20px;
  font-size: clamp(34px, 3.5vw, 52px);
}

.site-header {
  position: sticky;
  top: 0;
  z-index: 50;
  background: #fff;
  padding: 0;
}

.site-header .container {
  background: transparent !important;
  box-shadow: none !important;
  border-radius: 0 !important;
}

.site-header,
.site-header a {
  font-family: Inter, sans-serif !important;
  text-transform: none !important;
  letter-spacing: 0 !important;
}

.site-header .logo {
  position: static;
  grid-area: logo;
  display: flex;
  gap: 7px;
  align-items: center;
}

.site-header .logo-icon {
  width: 53px;
  height: auto;
  flex: 0 0 auto;
}

.site-header .logo-word {
  width: 272px;
  height: auto;
  flex: 0 0 auto;
}

.site-header .header-main {
  display: grid;
  grid-template-columns: 332px 98px 299px 67px 210px;
  grid-template-areas:
    "logo city phone socials call"
    "subline . time . .";
  align-items: center;
  justify-content: space-between;
  column-gap: 16px;
  row-gap: 8px;
  padding: 12px 0 10px;
}

.site-header .logo-subline {
  position: static;
  grid-area: subline;
  width: 280px;
  height: auto;
}

.site-header .city-line {
  position: static;
  grid-area: city;
  width: 98px;
  height: auto;
}

.site-header .phone-line {
  position: static;
  grid-area: phone;
  width: 299px;
  height: auto;
}

.site-header .time-line {
  position: static;
  grid-area: time;
  width: 225px;
  height: auto;
}

.site-header .socials {
  position: static;
  grid-area: socials;
  display: flex;
  gap: 10px;
  align-items: center;
}

.site-header .socials img {
  width: auto;
  height: 28px;
}

.site-header .socials img:first-child {
  width: 29px;
}

.site-header .socials img:last-child {
  width: 28px;
}

.site-header .call-link {
  position: static;
  grid-area: call;
  justify-self: end;
}

.site-header .call-link img {
  width: 210px;
  height: auto;
}

.footer-top .logo {
  position: static;
  display: flex;
  align-items: center;
  gap: 7px;
}

.footer-top .logo-icon {
  width: 53px;
  height: 53px;
  flex: 0 0 auto;
}

.footer-top .logo-word {
  width: 272px;
  height: 53px;
  flex: 0 0 auto;
}

.site-header .nav-row {
  margin-top: 8px;
  min-height: 58px;
  padding-inline: 2px;
}

.site-header .main-nav {
  display: flex;
  align-items: center;
  justify-content: space-between;
  width: 100%;
  gap: 8px;
}

.site-header .main-nav a {
  height: 58px;
  display: grid;
  place-items: center;
  width: auto !important;
  padding: 0 8px;
  font-family: Inter, sans-serif !important;
  font-size: 20px;
  font-weight: 600;
  line-height: 24px;
  white-space: nowrap;
}

.site-header .main-nav a.active {
  font-weight: 700;
}

.site-header .main-nav .w-101 {
  width: 101px;
}

.site-header .main-nav .w-104 {
  width: 104px;
}

.site-header .main-nav .w-124 {
  width: 124px;
}

.site-header .main-nav .w-125 {
  width: 125px;
}

.site-header .main-nav .w-126 {
  width: 126px;
}

.site-header .main-nav .w-174 {
  width: 174px;
}

.hero {
  position: relative;
  display: grid;
  grid-template-columns: 707px 538px;
  justify-content: space-between;
  column-gap: 32px;
  align-items: start;
  margin-top: 42px;
  min-height: 331px;
  padding: 32px var(--panel-inset) 36px;
}

.hero-left {
  width: 707px;
}

.hero-left p {
  max-width: 621px;
  margin-top: 32px;
  font-size: 20px;
  font-weight: 300;
  line-height: 1.5;
}

.consult-link {
  display: inline-block;
  margin-top: 23px;
}

.consult-link img {
  width: 316px;
  height: 70px;
}

.hero-right {
  position: relative;
  left: auto;
  top: auto;
  width: 100%;
  max-width: 538px;
  height: 316px;
  justify-self: end;
}

.hero-card {
  position: absolute;
  overflow: hidden;
  border-radius: 20px;
}

.hero-card.card-left {
  left: 0;
  top: 0;
  width: 254px;
  height: 227px;
}

.hero-card.card-right {
  left: auto;
  right: 0;
  top: 90px;
  width: 267px;
  height: 226px;
}

.hero-card img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.hero-banner {
  position: relative;
  margin-top: 85px;
  height: 297px;
  border-radius: 20px;
  overflow: hidden;
  isolation: isolate;
}

.hero-banner::before {
  content: "";
  position: absolute;
  inset: 0 auto 0 0;
  width: min(64%, 760px);
  background: linear-gradient(90deg, rgb(244 244 244 / 92%) 0%, rgb(244 244 244 / 84%) 45%, rgb(244 244 244 / 0%) 100%);
  z-index: 1;
}

.hero-banner > img {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
}

.hero-banner-text {
  position: absolute;
  left: 48px;
  top: 50%;
  transform: translateY(-50%);
  width: min(610px, 58%);
  color: #000;
  z-index: 2;
}

.hero-banner-text h3 {
  font-size: 35px;
  font-weight: 700;
  line-height: 1.18;
}

.hero-banner-text p {
  margin-top: 20px;
  font-size: 20px;
  font-weight: 700;
  line-height: 1.16;
}

.hero-banner-controls {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 18px;
  margin-top: 16px;
  min-height: 62px;
  border-radius: 14px;
  background: #efefef;
}

.hero-banner-arrow {
  display: grid;
  place-items: center;
  width: 56px;
  height: 56px;
  flex: 0 0 56px;
  padding: 0;
  border: 0;
  background: transparent;
  cursor: pointer;
  transition: border-color 0.2s ease, opacity 0.2s ease;
}

.hero-banner-arrow::before {
  content: "";
  width: 15px;
  height: 15px;
  border-top: 2.5px solid #7f7f7f;
  border-right: 2.5px solid #7f7f7f;
  transform-origin: center;
}

.hero-banner-arrow.prev::before {
  transform: rotate(-135deg);
  margin-left: 7px;
}

.hero-banner-arrow.next {
  border: 2px solid #111;
  border-radius: 2px;
}

.hero-banner-arrow.next::before {
  transform: rotate(45deg);
  margin-right: 7px;
}

.hero-banner-arrow:disabled {
  cursor: default;
  opacity: 0.4;
}

.hero-banner-arrow img {
  display: none !important;
}

.hero-banner-dots {
  display: flex;
  align-items: center;
  gap: 8px;
}

.hero-banner-dot {
  width: 12px;
  height: 12px;
  padding: 0;
  border: 0;
  border-radius: 50%;
  background: #d0d0d0;
  cursor: pointer;
  transition: background-color 0.2s ease, transform 0.2s ease;
}

.hero-banner-dot.active {
  background: #d60501;
  transform: scale(1.04);
}

.hero-banner-dot:focus-visible,
.hero-banner-arrow:focus-visible {
  outline: 2px solid #d60501;
  outline-offset: 2px;
}

.double-layout {
  display: grid;
  align-items: start;
  grid-template-columns: 1fr 575px;
  gap: 42px;
}

.text-card {
  margin-top: 17px;
}

.text-card h3 {
  max-width: 521px;
  font-size: 32px;
  font-weight: 400;
  line-height: 1.2;
}

.text-card p {
  max-width: 510px;
  margin-top: 24px;
  font-size: 20px;
  font-weight: 500;
  line-height: 1.5;
}

.text-card ul {
  max-width: 520px;
  margin: 14px 0 0;
  padding: 0;
  list-style: none;
}

.text-card li {
  position: relative;
  margin-top: 14px;
  padding-left: 28px;
  font-size: 20px;
  font-weight: 500;
  line-height: 1.4;
}

.text-card li::before {
  content: "✔";
  position: absolute;
  left: 0;
  top: 0;
  color: #ef0e00;
}

.text-card .btn {
  margin-top: 24px;
}

.calc-card {
  border: 1px solid #00000040;
  border-radius: 18px;
  box-shadow: 0 4px 22px rgb(0 0 0 / 25%);
  background: #ececec;
  padding: 36px 19px;
}

.calc-card h3 {
  text-align: center;
  font-size: 20px;
  font-weight: 700;
  line-height: 1.2;
}

.calc-accent {
  margin-top: 12px;
  text-align: center;
  color: #ed1000;
  font-size: 20px;
  font-weight: 700;
  line-height: 1.2;
}

.calc-grid {
  display: grid;
  grid-template-columns: 164px 128px 196px;
  gap: 20px;
  justify-content: center;
  margin-top: 25px;
}

.calc-grid label,
.phone-label {
  display: grid;
  gap: 12px;
  text-align: center;
  font-size: 15px;
  font-weight: 700;
}

.calc-card input {
  width: 128px;
  height: 32px;
  border: 1px solid #00000066;
  border-radius: 9px;
  background: #fff;
  padding: 0 10px;
  font-size: 18px;
  font-weight: 500;
}

.calc-card .phone-label {
  width: 491px;
  margin: 0 auto;
  text-align: left;
  font-size: 18px;
}

.calc-card .phone-label input {
  width: 488px;
  height: 42px;
  border-radius: 8px;
}

input {
  max-width: 100%;
  font-family: Inter, sans-serif;
}

.calc-result {
  width: 491px;
  margin: 25px auto;
  display: grid;
  gap: 21px;
  font-size: 18px;
  font-weight: 700;
  line-height: 1.2;
}

.calc-result strong {
  display: block;
}

.calc-result p {
  margin: 0;
}

.calc-card .btn-wide {
  width: 489px;
  height: 52px;
  margin: 0 auto;
  padding: 0 10px;
  border-radius: 12px;
  font-size: 20px;
  line-height: 1;
}

.agree {
  width: 488px;
  margin: 25px auto 0;
  display: flex;
  align-items: flex-start;
  gap: 10px;
  font-size: 15px;
  font-weight: 700;
  line-height: 1.2;
}

.agree input {
  flex: 0 0 auto;
  width: 15px;
  height: 15px;
  margin-top: 2px;
  border-radius: 2px;
}

.tabs {
  display: flex;
  justify-content: center;
  gap: 10px;
  margin-bottom: 10px;
}

.tab {
  border: 1px solid #ffb4b4;
  border-radius: 8px;
  background: #fff;
  color: #333;
  padding: 10px 18px;
  font-size: 16px;
  font-weight: 500;
}

.tab-active {
  border-color: #ef0e00;
  color: #ef0e00;
}

.table-wrap {
  background: #fff;
  border-radius: 8px;
  box-shadow: var(--shadow-soft);
  overflow-x: auto;
}

table {
  width: 100%;
  min-width: 760px;
  border-collapse: collapse;
}

th,
td {
  border: 1px solid #d0d0d0;
  padding: 13px 14px;
  font-size: 14px;
  text-align: left;
}

thead th {
  background: #444;
  color: #fff;
  font-weight: 600;
}

.solutions-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 18px;
}

.solution-card {
  overflow: hidden;
  border-radius: 12px;
  box-shadow: var(--shadow-soft);
  background: #fff;
  padding-bottom: var(--card-padding-sm);
}

.solution-card img {
  height: 188px;
  object-fit: cover;
}

.solution-card h4 {
  margin: 12px var(--card-padding-sm) 0;
  min-height: 44px;
  font-size: 18px;
  font-weight: 700;
  line-height: 1.2;
}

.solution-card p {
  margin: 10px var(--card-padding-sm) 0;
  font-size: 20px;
  font-weight: 700;
}

.solution-card .btn {
  width: calc(100% - (var(--card-padding-sm) * 2));
  margin: var(--card-padding-sm);
}

.steps {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 16px;
}

.steps article {
  border-radius: 10px;
  background: #fff;
  box-shadow: var(--shadow-soft);
  padding: 18px 16px;
  text-align: center;
}

.steps span {
  display: inline-grid;
  place-items: center;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: #ffe3df;
  color: #db0800;
  font-size: 19px;
  font-weight: 700;
}

.steps h4 {
  margin-top: 10px;
  font-size: 19px;
}

.steps p {
  margin-top: 6px;
  font-size: 15px;
  color: #555;
}

.section-link {
  margin: 18px 0 0;
  text-align: center;
  font-size: 20px;
  font-weight: 600;
}

.section-link-red {
  color: #dc0500;
}

.chips {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  justify-content: center;
  margin-bottom: 18px;
}

.chip {
  border: 1px solid #d5d5d5;
  background: #fff;
  border-radius: 9px;
  padding: 8px 12px;
  font-size: 14px;
  font-weight: 500;
}

.chip-active {
  border-color: #ef0e00;
  color: #ef0e00;
}

.works-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
}

.works-grid img {
  height: 245px;
  border-radius: 10px;
  object-fit: cover;
}

.request-block {
  display: grid;
  grid-template-columns: 1fr 360px;
  gap: 22px;
  padding: 32px;
  border-radius: 18px;
  background: #fff;
  box-shadow: 0 4px 22px rgb(0 0 0 / 20%);
}

.request-card h3 {
  font-size: 39px;
  font-weight: 700;
  line-height: 1.15;
}

.request-card p {
  margin-top: 10px;
  font-size: 20px;
  color: #555;
}

.request-card label {
  display: grid;
  gap: 8px;
  margin: 20px 0;
  font-size: 20px;
  font-weight: 700;
}

.request-card input {
  height: 64px;
  font-size: 28px;
}

.request-image {
  overflow: hidden;
  border-radius: 12px;
}

.request-image img {
  height: 100%;
  object-fit: cover;
}

.about-banner img {
  height: 492px;
  border-radius: 10px;
  object-fit: cover;
}

.center-text {
  margin: -14px 0 24px;
  text-align: center;
  font-size: 32px;
  font-weight: 400;
}

.brands {
  display: flex;
  justify-content: center;
  gap: 24px;
  flex-wrap: wrap;
  margin-bottom: 28px;
  font-size: 58px;
  font-weight: 700;
}

.brands span:nth-child(1) {
  color: #d93025;
}

.brands span:nth-child(2) {
  color: #222;
}

.brands span:nth-child(3) {
  color: #8e7a58;
}

.brands span:nth-child(4) {
  color: #3157b8;
}

.about-subtitle {
  margin: 6px 0 16px;
  text-align: center;
  font-size: 32px;
  font-weight: 400;
}

.about-pills {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 14px;
  margin-bottom: 24px;
}

.about-pills span {
  border: 6px solid #e22718;
  border-radius: 40px;
  background: #fff;
  padding: 16px 10px;
  text-align: center;
  font-size: 20px;
  font-weight: 600;
}

.columns-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
}

.columns-2 article {
  background: #fff;
  border-radius: 10px;
  box-shadow: var(--shadow-soft);
  padding: 24px;
}

.columns-2 h3 {
  font-size: 28px;
}

.columns-2 p {
  margin-top: 10px;
  font-size: 18px;
  line-height: 1.45;
  color: #444;
}

.cert-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
}

.cert-card {
  padding: 12px;
  border-radius: 10px;
  box-shadow: var(--shadow-soft);
  background: #fff;
  text-align: center;
}

.cert-card img {
  height: 300px;
  border-radius: 8px;
  object-fit: cover;
}

.cert-card h4 {
  margin-top: 12px;
  font-size: 18px;
}

.cert-card a {
  display: inline-block;
  margin-top: 8px;
  color: #dc0500;
  font-size: 16px;
  font-weight: 600;
}

.reviews-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
}

.review {
  padding: var(--card-padding-md);
  border-radius: 10px;
  box-shadow: var(--shadow-soft);
  background: #fff;
}

.review h4 {
  font-size: 20px;
}

.review p:nth-child(2) {
  margin-top: 4px;
  color: #888;
}

.stars {
  margin-top: 8px;
  color: #ff1600;
  letter-spacing: 2px;
  font-size: 22px;
}

.review p:last-child {
  margin-top: 10px;
  font-size: 16px;
  line-height: 1.45;
}

.review a {
  display: inline-block;
  margin-top: 8px;
  text-decoration: underline;
  font-size: 16px;
}

.faq {
  display: grid;
  gap: 10px;
}

details {
  border: 1px solid #00000030;
  border-radius: 4px;
  background: #fff;
}

summary {
  cursor: pointer;
  padding: 16px 18px;
  font-size: 18px;
  font-weight: 600;
}

details p {
  padding: 0 18px 16px;
  font-size: 16px;
  line-height: 1.45;
  color: #444;
}

.articles-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
}

.articles-grid article {
  border-radius: 10px;
  box-shadow: var(--shadow-soft);
  background: #fff;
  padding: 12px;
}

.articles-grid img {
  height: 240px;
  border-radius: 8px;
  object-fit: cover;
}

.articles-grid h4 {
  margin-top: 12px;
  font-size: 21px;
  line-height: 1.25;
}

.articles-grid p {
  margin-top: 8px;
  font-size: 16px;
  color: #555;
}

.site-footer {
  margin-top: 70px;
  background: #fff;
  border-top: 1px solid #e8e8e8;
}

.footer-top {
  display: grid;
  grid-template-columns: 1.2fr 1fr 1fr 1fr;
  gap: 22px;
  padding: 26px 0;
}

.footer-top h4 {
  margin-bottom: 10px;
  font-size: 18px;
}

.footer-top p {
  margin-top: 6px;
  color: #555;
  font-size: 15px;
}

.footer-bottom {
  padding: 14px;
  text-align: center;
  color: #f1f1f1;
  background: #666;
}

@media (width <= 1200px) {
  .site-header .header-main {
    display: grid;
    grid-template-columns: 1fr;
    grid-template-areas:
      "logo"
      "subline"
      "city"
      "phone"
      "time"
      "socials"
      "call";
    justify-items: center;
    row-gap: 10px;
    min-height: auto;
    padding-top: 18px;
    padding-bottom: 10px;
  }

  .site-header .logo {
    justify-self: center;
  }

  .site-header .logo-subline,
  .site-header .city-line,
  .site-header .phone-line,
  .site-header .time-line,
  .site-header .socials,
  .site-header .call-link {
    position: static;
  }

  .site-header .socials {
    display: flex;
  }

  .site-header .call-link {
    justify-self: center;
  }

  .site-header .nav-row {
    margin-top: 6px;
    padding-inline: 2px;
  }

  .site-header .main-nav {
    justify-content: flex-start;
    flex-wrap: nowrap;
    overflow-x: auto;
    white-space: nowrap;
  }

  .site-header .main-nav a {
    width: auto !important;
    padding: 0 10px;
    font-size: 16px;
  }

  .hero {
    grid-template-columns: 1fr;
    margin-top: 24px;
    min-height: auto;
    padding: 24px var(--panel-inset);
  }

  .hero-left {
    width: 100%;
  }

  .hero-right {
    position: static;
    width: 100%;
    height: auto;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-top: 24px;
  }

  .hero-card {
    position: static;
    width: auto !important;
    height: auto !important;
  }

  .hero-card img {
    height: 220px;
  }

  .hero-banner {
    margin-top: 24px;
    height: 297px;
  }

  .hero-banner > img {
    width: 100%;
    height: 100%;
  }

  .hero-banner-text {
    width: min(560px, 68%);
    top: 50%;
    transform: translateY(-50%);
    left: 24px;
  }

  .hero-banner-text h3 {
    font-size: clamp(24px, 3vw, 35px);
  }

  .hero-banner-controls {
    margin-top: 12px;
  }

  .double-layout,
  .request-block,
  .columns-2 {
    grid-template-columns: 1fr;
  }

  .solutions-grid,
  .cert-grid,
  .reviews-grid,
  .articles-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .about-pills {
    grid-template-columns: repeat(2, 1fr);
  }

  .steps {
    grid-template-columns: repeat(3, 1fr);
  }

  .works-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .footer-top {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (width <= 768px) {
  .container {
    width: 100%;
    padding-inline: 12px;
  }

  .site-header .logo-icon {
    width: 45px;
    height: 45px;
  }

  .site-header .logo-word {
    width: 230px;
    height: 45px;
  }

  .site-header .logo-subline {
    width: 230px;
    height: auto;
  }

  .site-header .phone-line {
    width: 280px;
    height: auto;
  }

  .site-header .time-line {
    width: 210px;
  }

  .hero-left p {
    margin-top: 26px;
    font-size: 18px;
  }

  .hero-card img {
    height: 170px;
  }

  .hero-banner-text {
    width: min(380px, 78%);
    top: 50%;
    transform: translateY(-50%);
    left: 16px;
  }

  .hero-banner-text p {
    font-size: 15px;
  }

  .hero-banner-controls {
    gap: 12px;
    min-height: 54px;
    margin-top: 10px;
  }

  .hero-banner-arrow {
    width: 44px;
    height: 44px;
    flex: 0 0 44px;
  }

  .hero-banner-arrow::before {
    width: 12px;
    height: 12px;
    border-top-width: 2px;
    border-right-width: 2px;
  }

  .hero-banner-arrow.next {
    border-width: 1.5px;
  }

  .hero-banner-dot {
    width: 10px;
    height: 10px;
  }

  .calc-card {
    padding: 24px 14px;
  }

  .calc-card h3 {
    font-size: 20px;
  }

  .calc-accent {
    font-size: 20px;
  }

  .calc-grid {
    width: 100%;
    grid-template-columns: 1fr;
    gap: 12px;
    margin-top: 18px;
  }

  .calc-grid label,
  .phone-label {
    font-size: 15px;
  }

  .calc-card input {
    width: 100%;
    height: 42px;
    border-radius: 8px;
  }

  .calc-card .phone-label,
  .calc-result,
  .calc-card .btn-wide,
  .agree {
    width: 100%;
  }

  .calc-result {
    gap: 16px;
    font-size: 18px;
    margin: 18px auto;
  }

  .calc-card .btn-wide {
    font-size: 20px;
  }

  .agree {
    margin-top: 18px;
    font-size: 14px;
  }

  .request-card input {
    height: 58px;
    font-size: 34px;
    border-radius: 14px;
  }

  .solutions-grid,
  .steps,
  .works-grid,
  .cert-grid,
  .reviews-grid,
  .articles-grid,
  .footer-top,
  .about-pills {
    grid-template-columns: 1fr;
  }

  .brands {
    font-size: 40px;
  }

  .center-text {
    font-size: 24px;
  }
}

@media (width <= 520px) {
  h2 {
    margin-bottom: 22px;
  }

  .btn {
    font-size: 20px;
  }

  .hero-right {
    grid-template-columns: 1fr;
  }

  .hero-card img {
    height: 210px;
  }

  .hero-banner-arrow {
    display: none;
  }

  .hero-banner-controls {
    min-height: 44px;
  }

  .hero-banner-text h3 {
    font-size: 28px;
  }

  .hero-banner-text p {
    font-size: 14px;
  }

  .request-block {
    padding: 16px;
  }

  .request-card h3 {
    font-size: 28px;
  }

  .request-card input {
    font-size: 22px;
  }
}



</style>

<header class="site-header">
      <div class="container header-main">
        <a href="#" class="logo">
          <img class="logo-icon" src="/upload/codex_home_20260424_logo-mark.png" alt="Логотип" />
          <img class="logo-word" src="/upload/codex_home_20260424_logo-wordmark.png" alt="К-ПОТОЛКИ" />
        </a>
        <img class="logo-subline" src="/upload/codex_home_20260424_logo-subline.png" alt="18 лет опыта, гарантия на все работы!" />
        <img class="city-line" src="/upload/codex_home_20260424_city-block.png" alt="Москва" />
        <img class="phone-line" src="/upload/codex_home_20260424_phone-block.png" alt="+7(495) 966-38-84" />
        <img class="time-line" src="/upload/codex_home_20260424_time-block.png" alt="Пн—Пт с 9-00 до 21-00" />
        <div class="socials">
          <img src="/upload/codex_home_20260424_social-wa.png" alt="WhatsApp" />
          <img src="/upload/codex_home_20260424_social-tg.png" alt="Telegram" />
        </div>
        <a href="#contacts" class="call-link">
          <img src="/upload/codex_home_20260424_call-button.png" alt="Заказать звонок" />
        </a>
      </div>
      <div class="container nav-row">
        <nav class="main-nav">
          <a class="w-125 active" href="#home">Главная</a>
          <a class="w-125" href="#catalog">Каталог</a>
          <a class="w-101" href="#photo">Фото</a>
          <a class="w-101" href="#price">Цены</a>
          <a class="w-126" href="#reviews">Отзывы</a>
          <a class="w-174" href="#works">Наши работы</a>
          <a class="w-174" href="#about">О компании</a>
          <a class="w-104" href="#promo">Акции</a>
          <a class="w-124" href="#contacts">Контакты</a>
        </nav>
      </div>
    </header>

    <main>
      <section class="container hero" id="home">
        <div class="hero-left">
          <h1>Натяжные потолки с установкой за 1 день</h1>
          <p>
            Качественная установка, натяжных потолков.
            Гарантия на все виды работ. Собственные бригады монтажников.
          </p>
          <a class="consult-link" href="#contacts">
            <img src="/upload/codex_home_20260424_consult-button.png" alt="Получить консультацию" />
          </a>
        </div>
        <div class="hero-right">
          <article class="hero-card card-left">
            <img src="/upload/codex_home_20260424_hero-image-left.png" alt="Натяжной потолок в спальне" />
          </article>
          <article class="hero-card card-right">
            <img src="/upload/codex_home_20260424_hero-image-right.png" alt="Натяжной потолок в гостиной" />
          </article>
        </div>
      </section>

      <section class="container hero-banner">
        <img src="/upload/codex_home_20260424_hero-wide-banner.png" alt="Скрытый карниз для штор" />
        <div class="hero-banner-text">
          <h3>Современное решение<br />скрытый карниз для штор ПК 14 / ПК 5</h3>
          <p>стильное решение, для современной отделки потолка</p>
        </div>
      </section>
      <div class="container hero-banner-controls" aria-label="Управление баннером">
        <button class="hero-banner-arrow prev" type="button" aria-label="Предыдущий слайд"></button>
        <div class="hero-banner-dots" aria-hidden="true">
          <button class="hero-banner-dot active" type="button" aria-label="Слайд 1"></button>
          <button class="hero-banner-dot" type="button" aria-label="Слайд 2"></button>
          <button class="hero-banner-dot" type="button" aria-label="Слайд 3"></button>
          <button class="hero-banner-dot" type="button" aria-label="Слайд 4"></button>
          <button class="hero-banner-dot" type="button" aria-label="Слайд 5"></button>
        </div>
        <button class="hero-banner-arrow next" type="button" aria-label="Следующий слайд"></button>
      </div>

      <section class="section container">
        <h2>Натяжные потолки</h2>
        <div class="double-layout">
          <article class="text-card">
            <h3>Количество вариантов отделки для потолков впечатляет.</h3>
            <p>
              Подвесные, побеленные, окрашенные, оклеенные обоями и натяжные
              потолки. В чем же отличие натяжных потолков от остальных?
            </p>
            <ul>
              <li>Функциональные и гипоаллергенные решения для любой комнаты</li>
              <li>Не боятся влажности, защищают и служат долго</li>
              <li>Идеальное решение и часть стильного дизайна интерьера</li>
            </ul>
            <button class="btn btn-small">Перейти в каталог</button>
          </article>

          <article class="calc-card">
            <h3>Калькулятор стоимости</h3>
            <p class="calc-accent">Узнайте стоимость за 30 секунд</p>
            <div class="calc-grid">
              <label>
                Площадь потолка
                <input type="number" value="20" />
              </label>
              <label>
                Кол-во углов
                <input type="number" value="4" />
              </label>
              <label>
                Кол-во светильников
                <input type="number" value="1" />
              </label>
            </div>
            <div class="calc-result">
              <p><strong>Цена потолка:</strong> 13100₽</p>
              <p><strong>Цена потолка в рассрочку:</strong> 2620₽ / мес.</p>
            </div>
            <label class="phone-label">
              Ваш телефон
              <input type="tel" placeholder="+7 (___) ___-__-__" />
            </label>
            <button class="btn btn-wide">Оставить заявку</button>
            <label class="agree">
              <input type="checkbox" checked />
              Я соглашаюсь на обработку персональных данных в соответствии с
              Политикой обработки персональных данных.
            </label>
          </article>
        </div>
      </section>

      <section class="section container" id="price">
        <h2>Наши цены</h2>
        <div class="tabs">
          <button class="tab tab-active">Тканевые потолки</button>
          <button class="tab">Световые потолки</button>
        </div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Наименование работ</th>
                <th>до 10 м²</th>
                <th>до 20 м²</th>
                <th>от 20 м²</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>Матовый потолок MSD EVOLUTION 320 см (Китай)</td>
                <td>1720₽</td>
                <td>1510₽</td>
                <td>1380₽</td>
              </tr>
              <tr>
                <td>Матовый потолок TEQTUM EURO 360 см (Германия)</td>
                <td>1830₽</td>
                <td>1670₽</td>
                <td>1570₽</td>
              </tr>
              <tr>
                <td>Тканевый потолок DESCOR D-Premium 360 см (Германия)</td>
                <td>2540₽</td>
                <td>2330₽</td>
                <td>2140₽</td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

      <section class="section container" id="catalog">
        <h2>Готовые решения</h2>
        <div class="solutions-grid">
          <article class="solution-card">
            <img src="https://k-potolki.intecwork1.ru/upload/home_migr_kuhnya_24e74a034e5f.jpg" alt="На кухню" />
            <h4>На кухню</h4>
            <p>от 12 060₽</p>
            <button class="btn btn-small">Заказать</button>
          </article>
          <article class="solution-card">
            <img src="https://k-potolki.intecwork1.ru/upload/home_migr_vanna_1cc82731b84d.jpg" alt="В ванной" />
            <h4>В ванной</h4>
            <p>от 9 800₽</p>
            <button class="btn btn-small">Заказать</button>
          </article>
          <article class="solution-card">
            <img src="https://k-potolki.intecwork1.ru/upload/home_migr_gostinaya_0a08293a1a09.jpg" alt="В гостиной" />
            <h4>В гостиной</h4>
            <p>от 33 500₽</p>
            <button class="btn btn-small">Заказать</button>
          </article>
          <article class="solution-card">
            <img src="https://k-potolki.intecwork1.ru/upload/home_migr_korridor_2_2a3b715d749d.jpg" alt="В коридоре" />
            <h4>В коридоре</h4>
            <p>от 10 720₽</p>
            <button class="btn btn-small">Заказать</button>
          </article>
          <article class="solution-card">
            <img src="https://k-potolki.intecwork1.ru/upload/home_migr_spalnya_453090f66fa7.jpg" alt="В спальне" />
            <h4>В спальне</h4>
            <p>от 16 080₽</p>
            <button class="btn btn-small">Заказать</button>
          </article>
          <article class="solution-card">
            <img src="https://k-potolki.intecwork1.ru/upload/home_migr_detskaya_cd982da3db34.jpg" alt="В детской" />
            <h4>В детской</h4>
            <p>от 23 800₽</p>
            <button class="btn btn-small">Заказать</button>
          </article>
          <article class="solution-card">
            <img src="https://k-potolki.intecwork1.ru/upload/home_migr_basseyn_f1f52279a577.jpg" alt="В бассейне" />
            <h4>В бассейне</h4>
            <p>от 133 500₽</p>
            <button class="btn btn-small">Заказать</button>
          </article>
          <article class="solution-card">
            <img src="https://k-potolki.intecwork1.ru/upload/home_migr_natyazhnoy_potolok_s_podsvetkoy14_1_b85997ed4b9b.jpg" alt="С подсветкой" />
            <h4>С подсветкой</h4>
            <p>от 15 470₽</p>
            <button class="btn btn-small">Заказать</button>
          </article>
        </div>
      </section>

      <section class="section container">
        <h2>Как мы работаем?</h2>
        <div class="steps">
          <article><span>1</span><h4>Заявка</h4><p>Вы оставляете заявку на сайте</p></article>
          <article><span>2</span><h4>Встреча</h4><p>Замер и подбор решения</p></article>
          <article><span>3</span><h4>Смета</h4><p>Фиксируем цену в договоре</p></article>
          <article><span>4</span><h4>Договор</h4><p>Подписываем документы</p></article>
          <article><span>5</span><h4>Установка</h4><p>Чистый монтаж за 1 день</p></article>
        </div>
        <p class="section-link">Смотреть все решения →</p>
      </section>

      <section class="section container" id="works">
        <h2>Примеры наших работ</h2>
        <div class="chips">
          <button class="chip chip-active">Все</button>
          <button class="chip">Теневые</button>
          <button class="chip">Парящие</button>
          <button class="chip">Световые линии</button>
          <button class="chip">Матовые</button>
        </div>
        <div class="works-grid">
          <img src="https://k-potolki.intecwork1.ru/upload/home_migr_new1big_844ffcadad0a.jpg" alt="Работа 1" />
          <img src="https://k-potolki.intecwork1.ru/upload/home_migr_new2big_55627d48a495.jpg" alt="Работа 2" />
          <img src="https://k-potolki.intecwork1.ru/upload/home_migr_new3big_1971e26d8a7e.jpg" alt="Работа 3" />
          <img src="https://k-potolki.intecwork1.ru/upload/home_migr_new4big_fe1fceee9d1e.jpg" alt="Работа 4" />
          <img src="https://k-potolki.intecwork1.ru/upload/home_migr_new5big_d26d629c1fea.jpg" alt="Работа 5" />
          <img src="https://k-potolki.intecwork1.ru/upload/home_migr_new6big_5c89b2cf0174.jpg" alt="Работа 6" />
        </div>
        <p class="section-link section-link-red">Смотреть все работы →</p>
      </section>

      <section class="section container request-block" id="promo">
        <article class="request-card">
          <h3>Оставьте заявку сегодня и получите 10% скидку</h3>
          <p>Мы перезвоним в течение 15 минут и подготовим расчет.</p>
          <label>Ваш телефон <input type="tel" placeholder="+7 (___) ___-__-__" /></label>
          <button class="btn btn-wide">Получить скидку</button>
        </article>
        <div class="request-image">
          <img
            src="https://k-potolki.intecwork1.ru/upload/home_migr_free_conslt_girl_e14130884bdb.png"
            alt="Консультант"
          />
        </div>
      </section>

      <section class="section container" id="about">
        <div class="about-banner">
          <img
            src="https://k-potolki.intecwork1.ru/upload/home_migr_new10big_436b33e8e91d.jpg"
            alt="Теневой потолок"
          />
        </div>
        <h2>Производители потолков</h2>
        <p class="center-text">Работаем с проверенными европейскими производителями</p>
        <div class="brands">
          <span>TEQTUM</span><span>BAUF</span><span>Descor</span><span>MSD evolution</span>
        </div>
        <p class="about-subtitle">Вы нашли то, что нужно!</p>
        <div class="about-pills">
          <span>12+ лет опыта</span>
          <span>Гарантия до 15 лет</span>
          <span>Европейские материалы</span>
          <span>13 000+ установленных потолков</span>
        </div>
        <div class="columns-2">
          <article>
            <h3>Теневые потолки</h3>
            <p>
              Эффект парящего потолка за счет аккуратного теневого зазора по периметру.
              Идеально для современного интерьера.
            </p>
          </article>
          <article>
            <h3>Не щели, а тени</h3>
            <p>
              Используем профиль, который обеспечивает ровный технологичный контур без
              лишних вставок и декоративных заглушек.
            </p>
          </article>
        </div>
      </section>

      <section class="section container">
        <h2>Сертификаты качества</h2>
        <div class="cert-grid">
          <article class="cert-card">
            <img src="https://k-potolki.intecwork1.ru/upload/home_migr_k_sertifikatu_3f21d37fcc18.png" alt="Сертификат 1" />
            <h4>Сертификат материала</h4>
            <a href="#">Скачать</a>
          </article>
          <article class="cert-card">
            <img src="https://k-potolki.intecwork1.ru/upload/home_migr_k_sertifikatu_2_ffb8fe76d53c.png" alt="Сертификат 2" />
            <h4>Сертификат монтажа</h4>
            <a href="#">Скачать</a>
          </article>
          <article class="cert-card">
            <img src="https://k-potolki.intecwork1.ru/upload/home_migr_k_sertifikatu_3_b34297d28dc9.png" alt="Сертификат 3" />
            <h4>Сертификат безопасности</h4>
            <a href="#">Скачать</a>
          </article>
        </div>
      </section>

      <section class="section container" id="reviews">
        <h2>Отзывы наших клиентов</h2>
        <div class="reviews-grid">
          <article class="review">
            <h4>Влад</h4>
            <p>10.02.2025</p>
            <div class="stars">★★★★★</div>
            <p>Сделали быстро и аккуратно, цена совпала с расчетом.</p>
            <a href="#">Подробнее</a>
          </article>
          <article class="review">
            <h4>Антон</h4>
            <p>03.01.2025</p>
            <div class="stars">★★★★★</div>
            <p>Отличная команда, все объяснили и предложили оптимальный вариант.</p>
            <a href="#">Подробнее</a>
          </article>
          <article class="review">
            <h4>Роман</h4>
            <p>25.10.2024</p>
            <div class="stars">★★★★★</div>
            <p>Монтаж в ванной за один день. Результатом полностью доволен.</p>
            <a href="#">Подробнее</a>
          </article>
        </div>
      </section>

      <section class="section container">
        <h2>Вопросы и ответы</h2>
        <div class="faq">
          <details open>
            <summary>Сколько времени занимает монтаж?</summary>
            <p>В среднем от 3 до 8 часов, зависит от площади и сложности.</p>
          </details>
          <details>
            <summary>Можно ли ставить потолки в ванной?</summary>
            <p>Да, используем влагостойкие полотна, подходящие для влажных зон.</p>
          </details>
          <details>
            <summary>Есть ли гарантия на работы?</summary>
            <p>Да, предоставляем официальную гарантию на материалы и монтаж.</p>
          </details>
          <details>
            <summary>Работаете ли вы с рассрочкой?</summary>
            <p>Да, доступны варианты беспроцентной рассрочки.</p>
          </details>
          <details>
            <summary>Насколько заметен шов на натяжном потолке?</summary>
            <p>Шов практически не заметен. Также доступны бесшовные полотна.</p>
          </details>
          <details>
            <summary>Каковы сроки установки потолка?</summary>
            <p>Потолок площадью 15 м² обычно устанавливается за 3-4 часа.</p>
          </details>
          <details>
            <summary>Какие светильники лучше выбрать?</summary>
            <p>Подойдут современные LED-модели с низкой теплоотдачей.</p>
          </details>
          <details>
            <summary>Насколько вредны натяжные потолки?</summary>
            <p>Используем сертифицированные материалы, безопасные для жилья.</p>
          </details>
        </div>
      </section>

      <section class="section container" id="photo">
        <h2>Полезные статьи</h2>
        <div class="articles-grid">
          <article>
            <img src="https://k-potolki.intecwork1.ru/upload/home_migr_01_29_8dced1997953.jpg" alt="Статья 1" />
            <h4>Чёрная окантовка по периметру натяжного потолка</h4>
            <p>Стильный выбор для современного интерьера.</p>
          </article>
          <article>
            <img src="https://k-potolki.intecwork1.ru/upload/home_migr__D0_9D_D0_B0_D1_82_D1_8F_D0_B6_D0_BD_D0__97320b44ba45.jpg" alt="Статья 2" />
            <h4>Этапы монтажа и методы установки натяжных потолков</h4>
            <p>Что нужно знать до начала работ.</p>
          </article>
          <article>
            <img src="https://k-potolki.intecwork1.ru/upload/home_migr_dvuhurovnevyy_natyazhnoy_potolok_0_014fc91b1438.jpg" alt="Статья 3" />
            <h4>Натяжной потолок под ключ: состав услуги и цена</h4>
            <p>Разбираем стоимость и комплектацию.</p>
          </article>
        </div>
      </section>
    </main>

    <footer class="site-footer" id="contacts">
      <div class="container footer-top">
        <a href="#" class="logo">
          <img class="logo-icon" src="/upload/codex_home_20260424_logo-mark.png" alt="Логотип" />
          <img class="logo-word" src="/upload/codex_home_20260424_logo-wordmark.png" alt="К-ПОТОЛКИ" />
        </a>
        <div>
          <h4>Телефоны</h4>
          <p>+7 (495) 966-38-84</p>
          <p>Пн-Пт с 9:00 до 21:00</p>
        </div>
        <div>
          <h4>Меню</h4>
          <p>Каталог</p>
          <p>Цены</p>
          <p>Отзывы</p>
        </div>
        <div>
          <h4>Адрес</h4>
          <p>г. Москва</p>
          <p>info@k-potolki.ru</p>
        </div>
      </div>
      <div class="footer-bottom">© <span id="year"></span> К-Потолки. Все права защищены.</div>
    </footer>

    <script>
      document.getElementById("year").textContent = new Date().getFullYear();

      // Bitrix fallback: hide sibling containers and template chrome around this block.
      document.addEventListener("DOMContentLoaded", () => {
        const localHeader = document.querySelector("header.site-header");
        const localContainer = localHeader?.closest("div[class^='container-']");
        const contentContainer = localContainer?.parentElement;

        if (contentContainer && contentContainer.className.includes("container-")) {
          [...contentContainer.children].forEach((node) => {
            if (node !== localContainer) node.style.display = "none";
          });
        }

        document
          .querySelectorAll(".intec-template-layout-header, .intec-template-layout-footer, body > .notification")
          .forEach((node) => {
            node.style.display = "none";
          });

        const heroBanner = document.querySelector(".hero-banner");
        const heroBannerImage = heroBanner?.querySelector("img");
        const heroBannerTitle = heroBanner?.querySelector(".hero-banner-text h3");
        const heroBannerSubtitle = heroBanner?.querySelector(".hero-banner-text p");
        const prevButton = document.querySelector(".hero-banner-arrow.prev");
        const nextButton = document.querySelector(".hero-banner-arrow.next");
        const dotButtons = [...document.querySelectorAll(".hero-banner-dot")];

        const slideTextTitle = "Современное решение<br />скрытый карниз для штор ПК 14 / ПК 5";
        const slideTextSubtitle = "стильное решение, для современной отделки потолка";
        const bannerSlides = [
          { image: "/upload/codex_home_20260424_hero-wide-banner.png", title: slideTextTitle, subtitle: slideTextSubtitle },
          { image: "/upload/home_migr_new1big_844ffcadad0a.jpg", title: slideTextTitle, subtitle: slideTextSubtitle },
          { image: "/upload/home_migr_new2big_55627d48a495.jpg", title: slideTextTitle, subtitle: slideTextSubtitle },
          { image: "/upload/home_migr_new3big_1971e26d8a7e.jpg", title: slideTextTitle, subtitle: slideTextSubtitle },
          { image: "/upload/home_migr_new4big_fe1fceee9d1e.jpg", title: slideTextTitle, subtitle: slideTextSubtitle },
        ];

        if (!heroBannerImage || !heroBannerTitle || !heroBannerSubtitle || !prevButton || !nextButton || dotButtons.length === 0) {
          return;
        }

        let activeSlide = 0;
        let autoplayId = null;

        const renderSlide = (index) => {
          const normalizedIndex = (index + bannerSlides.length) % bannerSlides.length;
          const slide = bannerSlides[normalizedIndex];
          activeSlide = normalizedIndex;

          heroBannerImage.src = slide.image;
          heroBannerTitle.innerHTML = slide.title;
          heroBannerSubtitle.textContent = slide.subtitle;

          dotButtons.forEach((dot, dotIndex) => {
            dot.classList.toggle("active", dotIndex === activeSlide);
          });
        };

        const nextSlide = () => renderSlide(activeSlide + 1);
        const prevSlide = () => renderSlide(activeSlide - 1);

        const stopAutoplay = () => {
          if (autoplayId) {
            clearInterval(autoplayId);
            autoplayId = null;
          }
        };

        const startAutoplay = () => {
          stopAutoplay();
          autoplayId = setInterval(nextSlide, 5000);
        };

        prevButton.addEventListener("click", () => {
          prevSlide();
          startAutoplay();
        });

        nextButton.addEventListener("click", () => {
          nextSlide();
          startAutoplay();
        });

        dotButtons.forEach((dot, index) => {
          dot.addEventListener("click", () => {
            renderSlide(index);
            startAutoplay();
          });
        });

        heroBanner.addEventListener("mouseenter", stopAutoplay);
        heroBanner.addEventListener("mouseleave", startAutoplay);

        renderSlide(0);
        startAutoplay();
      });
    </script>





  <?require($_SERVER["DOCUMENT_ROOT"]."/bitrix/footer.php");?>