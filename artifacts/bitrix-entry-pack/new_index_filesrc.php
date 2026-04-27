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

.hero-carousel {
  margin-top: 85px;
  display: grid;
  gap: 8px;
}

.hero-banner {
  position: relative;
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
  margin-top: 0;
  min-height: 80px;
  border-radius: 14px;
  background: #efefef;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: flex-start;
  padding: 10px 0 8px;
}

.hero-banner-dots {
  display: flex;
  align-items: center;
  gap: 7px;
}

.hero-banner-dot {
  width: 10px;
  height: 10px;
  padding: 0;
  border: 0;
  border-radius: 50%;
  background: #d9d9d9;
  cursor: pointer;
  transition: background-color 0.2s ease;
}

.hero-banner-dot.active {
  background: #d60501;
}

.hero-banner-arrows {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 66px;
  margin-top: 6px;
}

.hero-banner-arrow {
  width: 50px;
  height: 50px;
  padding: 0;
  border: 0;
  background: transparent;
  cursor: pointer;
}

.hero-banner-arrow img {
  width: 50px;
  height: 50px;
  display: block;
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

  .hero-carousel {
    margin-top: 24px;
  }

  .hero-banner {
    height: 297px;
  }

  .hero-banner > img {
    width: 100%;
    height: 100%;
  }

  .hero-banner-text {
    width: min(560px, 68%);
    top: 40px;
    left: 24px;
  }

  .hero-banner-text h3 {
    font-size: clamp(24px, 3vw, 35px);
  }

  .hero-banner-controls {
    min-height: 76px;
  }

  .hero-banner-arrows {
    gap: 50px;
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
    width: min(430px, 82%);
    top: 30px;
    left: 16px;
  }

  .hero-banner-text p {
    margin-top: 14px;
    font-size: 15px;
  }

  .hero-banner-controls {
    min-height: 66px;
    padding: 8px 0 6px;
  }

  .hero-banner-arrows {
    gap: 30px;
    margin-top: 6px;
  }

  .hero-banner-arrow,
  .hero-banner-arrow img {
    width: 42px;
    height: 42px;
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

  .hero-banner-controls {
    min-height: 58px;
    padding: 7px 0 5px;
  }

  .hero-banner-arrows {
    gap: 22px;
    margin-top: 4px;
  }

  .hero-banner-arrow,
  .hero-banner-arrow img {
    width: 34px;
    height: 34px;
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

      <section class="container hero-carousel">
        <div class="hero-banner">
          <img src="/upload/codex_home_20260424_hero-wide-banner.png" alt="Скрытый карниз для штор" />
          <div class="hero-banner-text">
            <h3>Современное решение<br />скрытый карниз для штор ПК 14 /<br />ПК 5</h3>
            <p>стильное решение, для современной отделки потолка</p>
          </div>
        </div>
        <div class="hero-banner-controls" aria-label="Управление баннером">
          <div class="hero-banner-dots">
            <button class="hero-banner-dot" type="button" aria-label="Слайд 1"></button>
            <button class="hero-banner-dot" type="button" aria-label="Слайд 2"></button>
            <button class="hero-banner-dot active" type="button" aria-label="Слайд 3"></button>
            <button class="hero-banner-dot" type="button" aria-label="Слайд 4"></button>
            <button class="hero-banner-dot" type="button" aria-label="Слайд 5"></button>
          </div>
          <div class="hero-banner-arrows">
            <button class="hero-banner-arrow prev" type="button" aria-label="Предыдущий слайд">
              <img src="data:image/png;base64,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" alt="" />
            </button>
            <button class="hero-banner-arrow next" type="button" aria-label="Следующий слайд">
              <img src="data:image/png;base64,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" alt="" />
            </button>
          </div>
        </div>
      </section>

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

        const slideTextTitle = "Современное решение<br />скрытый карниз для штор ПК 14 /<br />ПК 5";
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
