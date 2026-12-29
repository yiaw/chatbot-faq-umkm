<p align="center"><img src="assets/logo.svg" width="96" alt="Chatbot FAQ UMKM logo"></p>

# Chatbot FAQ UMKM

A rule-based FAQ chatbot for small business websites, with a product catalog, a cart, and order summaries sent to WhatsApp.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![No build step](https://img.shields.io/badge/build-none-green)](#installation)

**Live demo, nothing to install: https://yiaw.github.io/chatbot-faq-umkm/**

It works on a phone. Tap the **Tanya toko** ("Ask the shop") button in the bottom right corner, ask about the catalog or prices, build a cart, and see the order summary ready to send to WhatsApp. The demo uses a fictional shop, Kedai Kopi Senja. The shop is not real.

> Indonesian context: this chatbot is built for Indonesian small businesses (UMKM), where orders commonly close over WhatsApp. The chat interface, keyword matching, and config comments are in Indonesian, and prices are in rupiah.

Vanilla HTML, CSS, and JavaScript. No build step, no dependencies, no server. Embed it in any website.

## Features

- Quick replies for catalog, prices, opening hours, location, how to order, payment, delivery, and the cart.
- Free-text questions matched against Indonesian keywords in `logic.js`.
- A cart built from the "+ Keranjang" button on each product in the catalog.
- Order summaries that open a `wa.me` link with the message pre-filled, so the customer only presses send in WhatsApp.
- Friendly console warnings for common config mistakes: the placeholder WhatsApp number left unchanged, a number starting with `0`, an empty catalog, duplicate product ids, or a price written as a string. Customers never see these warnings, and the chatbot keeps running.
- Pure logic (intent matching, rupiah formatting, cart, order summary) kept separate in `logic.js` and covered by Node's built-in test runner.

## Installation

1. Copy these four files into your website: `config.js`, `logic.js`, `chatbot.js`, `chatbot.css`.
2. Replace the contents of `config.js` with your shop data, especially the WhatsApp number. The number `6281200000000` in that file is only an example and must be changed.
3. Paste this snippet before `</body>` on your page:

```html
<link rel="stylesheet" href="chatbot.css" />
<script src="config.js"></script>
<script src="logic.js"></script>
<script src="chatbot.js"></script>
```

Done. The "Tanya toko" button appears in the bottom right corner.

To try the demo locally, open `index.html` directly in a browser, or run a simple static server:

```bash
python3 -m http.server 8000
```

then open `http://localhost:8000`.

## Usage

All shop data lives in one file, `config.js`. You do not need to understand programming to edit it; change the text between the quotes, one field at a time:

- `namaToko`: the shop name shown in the chat header
- `sapaan`: the chatbot's first message
- `jamBuka`: opening hours text
- `lokasi` and `mapsUrl`: address and map link
- `pembayaran`: accepted payment methods. May be left empty; the chatbot then directs customers to the admin
- `pengiriman`: delivery and shipping cost text. May be left empty; the chatbot then directs customers to the admin
- `whatsapp`: the admin number in `62xxxxxxxxxxx` format, without `+` and without spaces. For example, `0812-3456-7890` is written as `6281234567890`
- `katalog`: the product list. Each product has a unique `id`, a `nama` (name), a `harga` (price in rupiah, as a number), and a `satuan` (unit)

Adding a product is one line:

```js
{ id: "nasi-ayam", nama: "Nasi Ayam Geprek", harga: 15000, satuan: "porsi" },
```

- `id`: a short product name, lowercase, no spaces, different for every product
- `nama`: the name customers read
- `harga`: a number only, no thousand separators and no `Rp`. Fifteen thousand is written `15000`
- `satuan`: for example `porsi` (portion), `gelas` (glass), `pcs`, or `kg`

Save, reload the page, tap **Tanya toko**, ask for `katalog`, and build one order until the WhatsApp button appears. If the page is blank or the button does not appear, a comma or quote was probably deleted; compare with the example above, or download `config.js` again and repeat slowly. If the button appears but orders do not arrive, open the browser console (F12, Console tab) and read the config warnings described under Features.

## How it works

`config.js` holds the shop data. `logic.js` holds the pure logic: keyword intent matching, rupiah formatting, cart operations, and order summary text. `chatbot.js` renders the chat widget and wires user input to that logic, and `chatbot.css` styles it. Nothing is sent to any server; the only outbound link is `wa.me`, opened when the customer presses the send-order button.

Tests (Node.js, no dependencies):

```bash
node --test
```

## Limitations

- This is **rule-based, not AI**. The chatbot only understands the keywords defined in `logic.js`. Questions outside that set get an honest "I don't understand" reply and a pointer to the admin.
- No payments, stock tracking, or automatic order recording. An order ends as a WhatsApp message; the admin confirms stock and payment.
- The cart is lost when the page reloads, because it is not stored anywhere.
- No data is sent to any server.

## Feedback

If you install this for your shop or a client's website, a short report helps a lot: what kind of shop, which part was confusing, which customer questions it could not answer. Open an issue at https://github.com/yiaw/chatbot-faq-umkm/issues. Questions and complaints are welcome there too; they are the input for the next improvement.

## Checking your keywords

If you edit the keyword lists in `logic.js`, run the checker before publishing. Intents are tested top to bottom and keywords match as word prefixes, so a duplicated keyword, a longer keyword shadowed by a shorter earlier one (for example `bayar` before `bayar dimana`), or a keyword containing uppercase letters or punctuation (for example `e-wallet`, which never matches after normalization) silently never fires. The checker reads `logic.js` as text and reports all three:

```bash
python3 tools/cek_intent.py
python3 tools/test_cek_intent.py
```

## License

MIT. See [LICENSE](LICENSE). Free to use for your business, including commercially.
