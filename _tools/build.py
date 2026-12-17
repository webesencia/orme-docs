#!/usr/bin/env python3
"""Builds the static documentation site of the Orme theme into the folder given as argument."""
import html
import os
import sys

OUT = sys.argv[1]
SUPPORT = "https://form.jotform.com/262695466571066"
COLORS = ["#E8623F", "#A9C58B", "#F2C14E", "#A6BDEB", "#C9B3EA"]

PAGES = []


def page(slug, title, lead, body):
    PAGES.append({"slug": slug, "title": title, "lead": lead, "body": body})


def table(rows, head=("Setting", "What it does")):
    out = ['<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>' % head]
    for a, b in rows:
        out.append("<tr><td><strong>%s</strong></td><td>%s</td></tr>" % (a, b))
    out.append("</tbody></table>")
    return "\n".join(out)


# ---------------------------------------------------------------- 01
page("index", "Getting started", "Orme files a shop like a printed catalog: one color per collection, one number per object. This guide takes you from the install to a finished home page.", """
<h2 id="install">Install the theme</h2>
<ol>
  <li>In your Shopify admin, open <strong>Online Store</strong>, then <strong>Themes</strong>.</li>
  <li>Add Orme from the Theme Store. It arrives in your theme library, unpublished.</li>
  <li>Click <strong>Customize</strong> to open the theme editor. Publish when you are ready.</li>
</ol>
<p>Orme comes in two presets. <strong>Orme</strong> is light, made for product photos on a white background. <strong>Noyer</strong> is dark, made for full photos. Both use the same sections and settings, so you can move from one look to the other with the colors of the theme settings.</p>

<h2 id="first-steps">The four first steps</h2>
<ol>
  <li><strong>Build your menus.</strong> In <strong>Content</strong>, <strong>Menus</strong>, put your collections in the main menu, in the order you want them numbered. Fill the footer menu with your information pages.</li>
  <li><strong>Check the catalog.</strong> In the theme editor, open <strong>Theme settings</strong>, <strong>Catalog</strong>. Each collection of the catalog menu gets a number, a color and a pictogram. See <a href="catalog.html">The catalog</a>.</li>
  <li><strong>Choose how photos are shown.</strong> In <strong>Theme settings</strong>, <strong>Products</strong>, pick <strong>Blend into the plate</strong> for photos on white, or <strong>Cover, cropped</strong> for full photos.</li>
  <li><strong>Compose the home page.</strong> Add the sections you need and pick their collections. See <a href="sections.html">Sections</a>.</li>
</ol>

<h2 id="menus">How the menus are used</h2>
<p>Orme reads three menus.</p>
""" + table([
    ("Catalog menu", "Set in <strong>Theme settings</strong>, <strong>Catalog</strong>. It decides the number, the color and the pictogram of each collection. By default it is your main menu."),
    ("Header menu", "Set in the <strong>Header</strong> section. By default it is your main menu. A link with sub-links opens the index menu."),
    ("Footer menu", "Set in the <strong>Footer</strong> section. By default it is the menu named Footer. The column takes the title of the menu."),
], head=("Menu", "Where it is set and what it does")) + """
<p>The simplest setup is one main menu that lists your collections: it serves as catalog menu and as header menu. If you want other links in the header, create a second menu for the catalog and select it in <strong>Theme settings</strong>, <strong>Catalog</strong>.</p>

<h2 id="languages">Languages</h2>
<p>The storefront text of the theme is translated into English, French, German, Spanish and Italian. The theme editor is available in English and French. Your own content is translated from <strong>Settings</strong>, <strong>Languages</strong> in your Shopify admin.</p>

<h2 id="help">Need a hand?</h2>
<p>Read the <a href="faq.html">FAQ</a> first. If your question is not there, write to us from the <a href="support.html">Support</a> page.</p>
""")

# ---------------------------------------------------------------- 02
page("catalog", "The catalog", "The catalog is what makes Orme different from other themes. One menu gives every collection a number, a color and a pictogram, and every page of the shop follows it.", """
<h2 id="how">How it works</h2>
<p>Open <strong>Theme settings</strong>, <strong>Catalog</strong> and select your <strong>Catalog menu</strong>. The collections of this menu are numbered in order: the first one gets the number 01, the color 01 and the pictogram 01. Links that do not point to a collection are not counted.</p>
<p>A product takes the code of its first collection found in the menu. Its plate, its tag and its buy button then wear the color of that collection everywhere in the shop.</p>

<h2 id="slots">Colors and pictograms</h2>
<p>The settings hold eight slots, <strong>Collection 01</strong> to <strong>Collection 08</strong>. Each slot has two settings.</p>
""" + table([
    ("Color", "The color of the collection: its band, the plates of its products, its tags. Slots 06 to 08 are empty by default. An empty color gives a neutral plate."),
    ("Pictogram", "A line drawing shown next to the number. Twelve are included: Plate, Saucepan, Lamp, Linen, Pencil, Cup, Bottle, Jar, Leaf, Book, Chair and Drop."),
]) + """
<p>From the ninth collection on, the colors start over at slot 01.</p>

<h2 id="text-on-color">Text on the colors</h2>
<p>You do not choose a text color for each collection. In <strong>Theme settings</strong>, <strong>Colors</strong>, set <strong>Dark text on color</strong> and <strong>Light text on color</strong>. The theme picks whichever of the two reads best on each collection color, on the plate and on the footer.</p>

<h2 id="where">Where the catalog shows</h2>
<ul>
  <li><strong>Header.</strong> Links to the catalog collections show their number of objects. The index menu lists every collection as a colored band.</li>
  <li><strong>Home page.</strong> The Ring hero, the Collections with fixed text, the Collection index and the Featured products all use the colors of the catalog.</li>
  <li><strong>Collection page.</strong> The band at the top takes the color, the number and the pictogram of the collection.</li>
  <li><strong>Product page.</strong> The title block shows the collection of the product, and the buy button takes its color.</li>
  <li><strong>Footer.</strong> The index column lists the collections of the catalog menu, with their number of objects.</li>
</ul>

<h2 id="sub-links">Sub-links</h2>
<p>If a collection of the catalog menu has sub-links, they are listed on its band in the Collection index section and in the index menu. Use them for product types or smaller collections.</p>

<h2 id="reference">References</h2>
<p>With <strong>Show the reference</strong> on, in <strong>Theme settings</strong>, <strong>Products</strong>, the SKU of the variant is shown as a catalog number, such as Nº 003. Give your products short numeric SKUs to get a clean numbering. Turn the setting off if your SKUs are internal codes.</p>
""")

# ---------------------------------------------------------------- 03
page("theme-settings", "Theme settings", "Theme settings apply to the whole shop. Open the theme editor and click the gear icon to find them.", """
<h2 id="colors">Colors</h2>
""" + table([
    ("Paper", "Background of the pages."),
    ("Plate", "Background of the product plates and of the summaries. Product photos on white melt into it."),
    ("Ink", "Text, rules and buttons."),
    ("Secondary text", "Captions, hints and secondary lines."),
    ("Footer", "The flat color of the footer."),
    ("Dark text on color", "The dark text used on light collection colors."),
    ("Light text on color", "The light text used on dark collection colors. The theme picks whichever of the two reads best on each collection color, on the plate and on the footer. On the plate, the text keeps the ink as long as it reaches a contrast of 4.5:1 there."),
    ("Favicon image", "Shown in the browser tab, scaled down to 32 x 32 px."),
]) + """
<p>The colors of the collections are set in <a href="catalog.html">Catalog</a>.</p>

<h2 id="typography">Typography</h2>
""" + table([
    ("Font", "One font, one weight: the hierarchy comes from size. The default is Bricolage Grotesque."),
    ("Type scale", "From 90 to 120 %. Multiplies every text size, from captions to giant titles."),
]) + """
<h2 id="catalog">Catalog</h2>
<p>The catalog menu, and a color and a pictogram for each of the eight collection slots. See <a href="catalog.html">The catalog</a>.</p>

<h2 id="products">Products</h2>
""" + table([
    ("Product images", "<strong>Blend into the plate</strong> suits photos on a white background: they melt into the plate. <strong>Cover, cropped</strong> suits full photos: they fill the plate, cropped. Blend needs a light plate: on a dark plate, the photos are shown as Cover."),
    ("Show the reference", "The SKU of the variant, shown as Nº 003."),
]) + """
<h2 id="social">Social media</h2>
<p>Enter the address of your Instagram, Facebook, TikTok, YouTube, Pinterest and X (Twitter) accounts. The icons of the networks with an address show in the footer.</p>

<h2 id="presets">The two presets</h2>
""" + table([
    ("Orme", "Paper #EFEFEA, plate #E2E3DC, ink #1A1C19, footer #2B46D6. Product images on Blend into the plate."),
    ("Noyer", "Paper #141512, plate #1F211C, ink #EDEBE3, footer #6E1F2A. Product images on Cover, cropped."),
], head=("Preset", "Main values")) + """
""")

# ---------------------------------------------------------------- 04
page("sections", "Sections", "Orme has twelve sections you can add to any page, plus the header and the footer. Each one has few settings: the design decides the rest.", """
<h2 id="header">Header</h2>
""" + table([
    ("Logo", "Empty: the shop name, in text. The image stands 30px high, on the line of the name."),
    ("Menu", "Links to the collection list, to all products and to the catalog collections show their number of objects. A link with sub-links opens the index menu. On phones, the whole menu is in it."),
]) + """
<p>The header also holds the search, the customer account and the cart with its count. The account link appears when customer accounts are active in your store.</p>

<h2 id="footer">Footer</h2>
""" + table([
    ("Menu", "The column takes the title of the menu."),
    ("Edition line", "Free text, at the start of the bottom line."),
    ("Newsletter form", "Subscribers join your customers, with the newsletter tag."),
    ("Follow on Shop", "Shown when Shop Pay is active."),
    ("Payment icons", "The payment methods active in the store, shown above the bottom line."),
    ("Country/region selector", "Shown when the store sells in more than one country."),
    ("Language selector", "Shown when the store has more than one language."),
]) + """
<p>The index column lists the collections of the catalog menu, with their number of objects. The social media icons come from <strong>Theme settings</strong>, <strong>Social media</strong>.</p>

<h2 id="ring-hero">Ring hero</h2>
<p>The opening of the home page: the products of a collection turn in a ring around the heading, each on the color of its collection.</p>
""" + table([
    ("Collection", "Its first twelve products turn in the ring, on the color of their collection. Fewer than twelve: the ring starts over."),
    ("Heading", "Each line of the text is a line of the heading."),
    ("Edition line", "Free text, above the ring on the left. On the right: the objects and collections of the catalog."),
]) + """
<p>A Pause button stops the ring. Visitors who ask their device for reduced motion see a still ring.</p>

<h2 id="collection-stack">Collections, fixed text</h2>
<p>Full-screen collections that follow one another while the text stays in place. Add up to eight <strong>Collection</strong> blocks.</p>
""" + table([
    ("Collection", "Its tag (catalog code and number of objects), its name in the counter, the link of the button."),
    ("Image", "Full screen, under the text. Empty: the image of the collection. The focal point sets the crop."),
    ("Heading", "The sentence shown over the image."),
    ("Featured product", "On a plate, at the bottom right."),
]) + """
<h2 id="collection-index">Collection index</h2>
<p>A band per collection of the catalog menu, with its number of objects. The sub-links of a collection in that menu are listed on its band. The only setting is the <strong>Heading</strong>.</p>

<h2 id="featured-products">Featured products</h2>
""" + table([
    ("Collection", "Its first five products: one large plate and four small ones."),
    ("Heading", "Each line of the text is a line of the heading."),
    ("Link to the collection", "[count] shows the number of objects of the collection."),
]) + """
<h2 id="brand-statement">Brand statement</h2>
<p>A large sentence about your shop, with a small photo inside the text and a wide image below.</p>
""" + table([
    ("Text", "The sentence, in very large."),
    ("Inline thumbnail", "At the start of the text. A photo on a white background melts into its small plate."),
    ("Link label and Link", "A link under the text, for your story page for example."),
    ("Image", "The wide image under the text."),
    ("Caption and Caption text", "Two short lines on the image."),
]) + """
<h2 id="image-with-text">Image with text</h2>
""" + table([
    ("Image", "The image of the section."),
    ("Image on the left", "Off: the image sits on the right."),
    ("Heading", "Each line of the text is a line of the heading."),
    ("Text", "Rich text: bold, italic, links and lists."),
    ("Link label and Link", "A link under the text."),
]) + """
<h2 id="rich-text">Rich text</h2>
<p>A <strong>Heading</strong>, a <strong>Text</strong> and a link, on the reading column.</p>

<h2 id="faq">FAQ</h2>
<p>A <strong>Heading</strong>, an optional <strong>Text</strong>, and up to 24 <strong>Question</strong> blocks. Each block has a <strong>Question</strong> and an <strong>Answer</strong>.</p>

<h2 id="newsletter">Newsletter</h2>
<p>A <strong>Heading</strong>, a <strong>Text</strong> and an email field. Subscribers join your customers, with email marketing accepted and the tag newsletter.</p>

<h2 id="video">Video</h2>
""" + table([
    ("Shopify video", "A video uploaded to your store files."),
    ("YouTube or Vimeo video", "Used without a Shopify video. Nothing loads from YouTube or Vimeo before the click."),
    ("Cover", "Shown until the video plays. A Shopify video has its own by default."),
    ("Heading", "Shown over the cover."),
]) + """
<h2 id="featured-product">Featured product</h2>
<p>A product with its buy buttons, on any page. Pick the <strong>Product</strong>, then arrange the same blocks as on the product page: Title, Price, Description, Variant picker, Buy buttons, Pickup in store, Custom Liquid and app blocks. See <a href="product-page.html">Product page</a>.</p>

<h2 id="custom-liquid">Custom Liquid</h2>
<p>App snippets or other code, shown as it is, without margins. Read <a href="custom-code.html">Custom code</a> before you use it.</p>
""")

# ---------------------------------------------------------------- 05
page("product-page", "Product page", "The product page has three sections: the Product, the Technical sheet and Goes with. Each element of the product is a block you can move or hide.", """
<h2 id="gallery">The gallery</h2>
<p>The first view is the media of the selected variant. With <strong>Theme settings</strong>, <strong>Products</strong> on Blend, the first photo of the product and the photos of the variants sit on the plate; the other photos fill the screen. The name of a view is the alt text of its media, so give your photos short alt texts such as Front, Detail or On the table.</p>
<p>The gallery shows images, Shopify videos, YouTube or Vimeo videos and 3D models. A product with one photo shows it alone, without the counter.</p>

<h2 id="blocks">Blocks of the Product section</h2>
""" + table([
    ("Title", "The collection, the status and the reference, then the name."),
    ("Price", "The price, the compare-at price, the unit price and the tax line. <strong>Note</strong>: a short text next to the price, the same for every product."),
    ("Description", "The description of the product."),
    ("Variant picker", "An option whose values have swatches (Shopify product options) shows them; any other option shows segments."),
    ("Buy buttons", "Quantity, add to cart and, with <strong>Show express payment</strong> on, Shopify's dynamic checkout buttons. A gift card product also shows the form to send it to a recipient. A product with subscriptions shows its purchase options."),
    ("Pickup in store", "Shown when the variant can be picked up at one of your locations (Settings, Shipping and delivery)."),
    ("Custom Liquid", "App snippets or other code."),
    ("App blocks", "The blocks of the apps you have installed."),
], head=("Block", "What it shows")) + """
<h2 id="status">The status of a product</h2>
<p>The tag of a product says one fact, in this order.</p>
""" + table([
    ("Sold out", "No variant is available."),
    ("Last pieces", "Shopify tracks the stock of every available variant and five pieces or fewer are left in all."),
    ("New", "The product has the tag <code>new</code>."),
], head=("Status", "When it shows")) + """
<h2 id="swatches">Color swatches</h2>
<p>Swatches come from Shopify, not from a theme setting. In the product, give the product a category, then connect the color option to the <strong>Color</strong> category metafield and choose a color for each value. The Variant picker then shows a swatch for each value. Options without swatches stay as text segments.</p>

<h2 id="specs">Technical sheet</h2>
<p>A table of facts about the product, with large figures above and folds below. It takes up to 24 blocks.</p>
""" + table([
    ("Figure", "A <strong>Label</strong> and a <strong>Value</strong> in very large, such as 24 cm. Three figures at most."),
    ("Row", "A <strong>Label</strong> and a <strong>Value</strong>: a line of the table."),
    ("Fold", "A <strong>Heading</strong> and a <strong>Content</strong>. Connect it to a product metafield, or write one text for every product."),
], head=("Block", "What it shows")) + """
<p>Connect each value to a product metafield to give each product its own. An empty value is left out. When the theme settings show the reference, it opens the table. The first fold is open.</p>
<p>To connect a value, click the connect icon next to the field in the theme editor and choose the metafield. See <a href="demo-stores.html#metafields">the metafields of the demo stores</a> for an example.</p>

<h2 id="goes-with">Goes with</h2>
<p>Shopify's recommendations: the complementary products first (set in the Shopify Search &amp; Discovery app), then the related ones, four at most. Without any, the heading is hidden. Below, the band of the collection of the product leads back to the listing.</p>
""")

# ---------------------------------------------------------------- 06
page("collections-search", "Collections and search", "Listings are where the catalog is the most visible: a colored band, a filter line, and the objects on plates or in a list.", """
<h2 id="collection">Collection page</h2>
<p>The band takes the color, the number and the pictogram of the collection in the catalog. Under it, the other collections of the catalog follow as thin bands.</p>
""" + table([
    ("Edition line", "Free text, at the top right of the band."),
    ("Story link", "Under the description: Read the story of the collection. Connect it to a collection metafield to give each collection its own."),
]) + """
<h3>Tiles</h3>
<p>Two optional blocks add a tile inside the grid. The tiles go after the 4th and the 8th object, on the first page and without filters.</p>
""" + table([
    ("Photo", "<strong>Image</strong> (empty: the image of the collection; without either, the tile is not shown), <strong>Label</strong>, <strong>Heading</strong> and <strong>Link</strong>."),
    ("Note", "<strong>Label</strong>, <strong>Text</strong> and <strong>Footnote</strong>, on a plain plate."),
], head=("Block", "Settings")) + """
<h2 id="filters">Filters and sort</h2>
<p>Orme shows the filters you set in Shopify. Install the free <strong>Shopify Search &amp; Discovery</strong> app to choose them and their order.</p>
<ul>
  <li>The first list filter of your shop becomes the tabs of the line, with All first and a count on each value. Product type works well there.</li>
  <li>The other filters and the sort open as a second line under the bar. Several values of one filter add up. The price filter has two fields.</li>
  <li>On a phone, the tabs scroll on one line and the other filters fold into one button.</li>
</ul>
<p>Filters shown as swatches in Search &amp; Discovery keep their swatches in the theme.</p>

<h2 id="views">Plates and list</h2>
<p>Visitors switch between two views. <strong>Plates</strong> shows each object on its plate, with its tag, its reference and its price. <strong>List</strong> shows one line per object with five columns: Number, Object, Type, Dimensions and Price.</p>
<p>The Dimensions column reads the product metafield <code>custom.dimensions</code> (single line text). Without it, the column stays empty.</p>
<p>Listings show twelve objects, then a tile loads the next twelve.</p>

<h2 id="quick-add">Adding to the cart from a plate</h2>
<p>On hover, a plate shows an add button in the color of the collection. A product with one variant goes straight to the cart, and a notification confirms it. A product with several variants leads to its page. A sold out product has no button.</p>

<h2 id="search">Search</h2>
<p>Search suggests objects, collections, pages and articles while the visitor types. The results page uses the same filter line and the same two views as a collection.</p>

<h2 id="list-collections">Collections list</h2>
<p>The page at <code>/collections</code> lists your collections as bands. The collections of the catalog menu keep their color and their number.</p>
""")

# ---------------------------------------------------------------- 07
page("cart-pages", "Cart and other pages", "The cart is a page, laid out like an order form. This chapter also covers the gift card, the content pages, the journal and the password page.", """
<h2 id="cart">Cart</h2>
<p>Adding an object shows a notification with a link to the cart. The cart itself is a full page: the objects on the left, the summary on the right.</p>
""" + table([
    ("Free shipping from", "Amount in the shop currency, converted for the other currencies. Use the threshold of your free shipping rate. Leave empty to hide the gauge."),
    ("Order note", "A field for a message with the order."),
    ("Note hint", "The example text shown in the empty note field."),
    ("Discount code", "A field to apply a discount code in the cart. Applied discounts show on each line and on the order."),
    ("Footnote", "A short line under the checkout button."),
]) + """
<p>The gauge only displays a message. Create the matching free shipping rate in <strong>Settings</strong>, <strong>Shipping and delivery</strong>.</p>
<p>The <strong>Goes with</strong> section under the cart shows the recommendations of its first object, without the objects already in the cart, and a band to continue shopping.</p>

<h2 id="gift-card">Gift cards</h2>
<p>A gift card product shows a form to send the card to a recipient, with an email, a name, a message and a date. The page of an issued gift card shows its balance, its code, a QR code and the Apple Wallet button.</p>

<h2 id="pages">Pages</h2>
<p>Pages use a reading column. The <strong>Page</strong> section has one setting, <strong>Contact form</strong>: next to the content, with messages sent to the store's email address. The template named <code>contact</code> has it switched on.</p>
<p>You can add any section under the content of a page. To give one page its own layout, create a template for it in the theme editor and assign it to the page.</p>

<h2 id="journal">Journal</h2>
<p>The blog shows your articles as tiles, two per row, with their title, their image and their excerpt. An article shows its image, its date and its author. Comments appear when you enable them for the blog in your Shopify admin.</p>

<h2 id="password">Password page and 404</h2>
<p>The password page shows your shop name, your message and the password field. Write the message in <strong>Online Store</strong>, <strong>Preferences</strong>. The 404 page offers a search field.</p>
""")

# ---------------------------------------------------------------- 08
page("demo-stores", "Recreate the demos", "The two demo stores only use the sections and settings of the theme. Here is how each one is built, so you can reproduce it with your own products.", """
<p>Demo images are not included with the theme. Use your own photos: on white for the Orme look, full frame for the Noyer look.</p>

<h2 id="orme">Orme, objects for the home</h2>
<ol>
  <li>Create five collections and add them to the catalog menu in this order: Table, Kitchen, Light, Linen, Desk. Under each one, add sub-links to its product types.</li>
  <li>Keep the default colors of <strong>Theme settings</strong>, <strong>Catalog</strong> and the pictograms Plate, Saucepan, Lamp, Linen and Pencil.</li>
  <li>Leave <strong>Product images</strong> on <strong>Blend into the plate</strong> and use packshots on a pure white background.</li>
  <li>Give each product a three-digit SKU, from 001 up.</li>
</ol>
<h3>Home page</h3>
""" + table([
    ("Ring hero", "A collection of twelve new products, the heading on two lines, the edition line Edition 04, winter 2026."),
    ("Collections, fixed text", "Five Collection blocks, one per catalog collection, each with a sentence and a featured product."),
    ("Collection index", "Heading: Collection index."),
    ("Featured products", "The collection of new products, with the link label The [count] new objects."),
    ("Brand statement", "One sentence about the house, a thumbnail of a mug, a wide photo of the workshop."),
], head=("Section", "Content")) + """
<h2 id="noyer">Noyer, a fine food shop</h2>
<ol>
  <li>Create five collections and add them to the catalog menu: Oils, Preserves, Spices, Tea, Sweets.</li>
  <li>In <strong>Theme settings</strong>, <strong>Colors</strong>: Paper #141512, Plate #1F211C, Ink #EDEBE3, Secondary text #9C9E94, Footer #6E1F2A, Dark text on color #141512, Light text on color #EDEBE3.</li>
  <li>In <strong>Theme settings</strong>, <strong>Catalog</strong>: colors #D9A441, #D45C39, #8FA36B, #E6B8A2 and #7FA8B8, with the pictograms Bottle, Jar, Saucepan, Cup and Plate.</li>
  <li>Set <strong>Product images</strong> to <strong>Cover, cropped</strong> and use full photos with a dark background.</li>
</ol>
<p>The home page uses the same five sections as Orme, with a collection named Harvest 2026 in the Ring hero and in the Featured products.</p>

<h2 id="metafields">Metafields</h2>
<p>Both demos use four product metafields, created in <strong>Settings</strong>, <strong>Metafields and metaobjects</strong>, all of the type single line text.</p>
""" + table([
    ("<code>custom.dimensions</code>", "Dimensions in Orme, net content in Noyer. Also read by the Dimensions column of the list view."),
    ("<code>custom.material</code>", "Material in Orme, ingredients in Noyer."),
    ("<code>custom.care</code>", "Care in Orme, storage in Noyer."),
    ("<code>custom.origin</code>", "Where the product is made."),
], head=("Metafield", "Use")) + """
<p>On the product template, the Technical sheet has one Row block per metafield, with its value connected to the metafield, and three Fold blocks with a text shared by every product.</p>

<h2 id="other-pages">Other pages</h2>
<ul>
  <li><strong>The story page</strong> is a page template with these sections under the content: Image with text, Rich text, Image with text, FAQ.</li>
  <li><strong>The collection page</strong> has a Photo tile that links to the journal and a Note tile.</li>
  <li><strong>The cart</strong> has a free shipping threshold of 90 in Orme and 60 in Noyer.</li>
  <li><strong>Filters</strong> come from the Shopify Search &amp; Discovery app, with Product type first, then Availability and Price.</li>
</ul>
""")

# ---------------------------------------------------------------- 09
faq = [
    ("My collections have no color. Why?", "A collection gets its color from the catalog menu. Check that the collection is a link of the menu selected in <strong>Theme settings</strong>, <strong>Catalog</strong>, and that its slot has a color. Slots 06 to 08 are empty by default."),
    ("How do I change the order of the numbers?", "Reorder the links of the catalog menu in <strong>Content</strong>, <strong>Menus</strong>. The first collection is 01, the second 02, and so on."),
    ("I have more than eight collections. What happens?", "They are all numbered. From the ninth collection on, the colors and pictograms start over at slot 01."),
    ("A product shows the wrong color.", "A product takes the code of its first collection found in the catalog menu. If it belongs to several collections of the menu, the one placed first in the menu wins."),
    ("My photos look cut, or they have a visible white box.", "This is the <strong>Product images</strong> setting in <strong>Theme settings</strong>, <strong>Products</strong>. Use <strong>Blend into the plate</strong> for photos on a pure white background and <strong>Cover, cropped</strong> for full photos. Blend needs a light plate: on a dark plate, the photos are shown as Cover."),
    ("How do I show color swatches?", "Give the product a category, connect its color option to the Color category metafield and choose a color for each value. See <a href=\"product-page.html#swatches\">Color swatches</a>."),
    ("How do I add filters to my collections?", "Install the free Shopify Search &amp; Discovery app and choose your filters there. The first list filter becomes the tabs of the filter line. See <a href=\"collections-search.html#filters\">Filters and sort</a>."),
    ("How do I mark a product as New?", "Add the tag <code>new</code> to the product. Remove the tag when it is no longer new."),
    ("When does Last pieces show?", "When Shopify tracks the stock of every available variant of the product and five pieces or fewer are left in all."),
    ("Can I hide the Nº references?", "Yes. Turn off <strong>Show the reference</strong> in <strong>Theme settings</strong>, <strong>Products</strong>."),
    ("Where do the product recommendations come from?", "From Shopify. Complementary products are chosen by you in the Shopify Search &amp; Discovery app. Related products are generated by Shopify from your catalog and your sales."),
    ("Is there a cart drawer?", "No. Adding an object shows a notification, and the cart is a full page. This is a choice of the design."),
    ("The free shipping gauge does not make shipping free.", "The gauge only shows a message. Create the free shipping rate with the same threshold in <strong>Settings</strong>, <strong>Shipping and delivery</strong>."),
    ("How do I use my logo instead of the shop name?", "Add it in the <strong>Header</strong> section, under <strong>Logo</strong>. The image stands 30px high. The footer always writes the shop name in text."),
    ("Can I change the font?", "Yes, in <strong>Theme settings</strong>, <strong>Typography</strong>. Orme uses one font and one weight, so choose a font that reads well in very large sizes."),
    ("Are the demo images included?", "No. The photos of the demo stores are not delivered with the theme. The sections show placeholders until you add your own."),
    ("How do I sell subscriptions?", "Install a subscription app that uses Shopify selling plans. The purchase options then show in the Buy buttons block, and the cart shows the plan of each line."),
    ("How do I update the theme?", "When a new version is available, Shopify shows an update notice in <strong>Online Store</strong>, <strong>Themes</strong>. The update keeps your settings and content. Changes made to the code are not carried over."),
    ("Does the theme respect reduced motion?", "Yes. Visitors who ask their device for reduced motion see the pages without the scroll animations and with a still ring."),
]
faq_html = "\n".join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in faq)
page("faq", "FAQ", "Short answers to the questions merchants ask most often.", faq_html)

# ---------------------------------------------------------------- 10
page("custom-code", "Custom code", "Orme is built to be set up from the theme editor. You can still add code where an app or a special need requires it.", """
<h2 id="where">Where to add code</h2>
<p>Use the <strong>Custom Liquid</strong> section on any page, or the <strong>Custom Liquid</strong> block inside the Product and Featured product sections. The code is shown as it is, without margins. Apps that provide app blocks can be added from the theme editor without any code.</p>

<h2 id="before">Before you edit the theme code</h2>
<ul>
  <li><strong>Duplicate your theme first.</strong> In <strong>Online Store</strong>, <strong>Themes</strong>, open the menu of the theme and choose <strong>Duplicate</strong>. Work on the copy and keep the original as a backup.</li>
  <li><strong>Code changes are not covered by support.</strong> We answer questions about the theme as delivered. We cannot debug or maintain code added to it.</li>
  <li><strong>Updates do not carry code changes over.</strong> A theme whose code was edited has to be updated by hand.</li>
</ul>
<p>For a custom feature, we recommend hiring a Shopify Partner. You can find one in the <a href="https://www.shopify.com/partners/directory">Shopify Partner Directory</a>.</p>
""")

# ---------------------------------------------------------------- 11
page("support", "Support", "We support every merchant who uses Orme. Requests go through one contact form.", """
<h2 id="contact">Contact us</h2>
<p><a class="btn" href="%s">Open the support form</a></p>
<p>Tell us the address of your store, what you expected and what happened, and attach a screenshot if you can. We reply within two business days, in English or in French.</p>

<h2 id="covered">What support covers</h2>
<ul>
  <li>Questions about the settings and the sections of the theme.</li>
  <li>Help to set up the catalog, the menus and the presets.</li>
  <li>Bugs in the theme as delivered. We fix them in an update.</li>
</ul>

<h2 id="not-covered">What it does not cover</h2>
<ul>
  <li>Changes to the design or to the code of the theme.</li>
  <li>The setup or the debugging of third-party apps.</li>
  <li>Questions about Shopify itself, such as payments, shipping or taxes. The <a href="https://help.shopify.com">Shopify Help Center</a> answers those.</li>
</ul>
<p>We offer custom work as a separate service, on quote. It is not part of the price of the theme.</p>
""" % SUPPORT)

# ---------------------------------------------------------------- 12
page("changelog", "Changelog", "What changed in each version of Orme.", """
<h2 id="v1-0-0">1.0.0, December 2026</h2>
<p>First release, with two presets: Orme and Noyer.</p>
""")

# ================================================================ template
CSS = """
:root{--paper:#EFEFEA;--plate:#E2E3DC;--ink:#1A1C19;--muted:#5E625B;--blue:#2B46D6;--c:#E8623F}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font:400 17px/1.55 "Bricolage Grotesque",system-ui,-apple-system,"Segoe UI",sans-serif}
a{color:inherit;text-underline-offset:3px}
a:hover{color:var(--blue)}
:focus-visible{outline:2px solid var(--blue);outline-offset:3px}
.skip{position:absolute;left:-999px}
.skip:focus{left:16px;top:16px;background:var(--ink);color:var(--paper);padding:8px 12px;z-index:9}
.wrap{display:grid;grid-template-columns:280px minmax(0,1fr);min-height:100vh}
nav{position:sticky;top:0;align-self:start;height:100vh;overflow:auto;padding:32px 24px;border-right:1px solid var(--ink)}
.brand{display:block;font-size:44px;line-height:.9;letter-spacing:-.04em;text-decoration:none;margin-bottom:6px}
.sub{color:var(--muted);font-size:14px;margin:0 0 28px}
nav ol{list-style:none;margin:0;padding:0}
nav li a{display:flex;gap:12px;padding:7px 0;text-decoration:none;border-bottom:1px solid color-mix(in srgb,var(--ink) 18%,transparent)}
nav li a span{color:var(--muted);font-variant-numeric:tabular-nums;min-width:22px}
nav li a[aria-current]{font-weight:600}
nav li a[aria-current] span{color:var(--ink)}
.band{background:var(--c);color:var(--ink);padding:56px 48px 40px}
.band .no{font-size:14px;letter-spacing:.02em}
h1{font-size:clamp(52px,8vw,112px);line-height:.88;letter-spacing:-.04em;font-weight:400;margin:10px 0 20px}
.lead{font-size:21px;line-height:1.4;max-width:34em;margin:0}
main{padding:16px 48px 72px;max-width:920px}
h2{font-size:32px;line-height:1.05;letter-spacing:-.02em;font-weight:400;margin:56px 0 14px;padding-top:16px;border-top:1px solid var(--ink)}
h3{font-size:21px;font-weight:600;margin:32px 0 8px}
p,ul,ol{margin:0 0 16px}
li{margin-bottom:6px}
code{font:14px/1.4 ui-monospace,SFMono-Regular,Menlo,monospace;background:var(--plate);padding:2px 6px;border-radius:3px}
table{width:100%;border-collapse:collapse;margin:8px 0 24px;font-size:16px}
th{text-align:left;font-weight:400;color:var(--muted);font-size:14px;padding:8px 12px 8px 0;border-bottom:1px solid var(--ink)}
td{vertical-align:top;padding:12px 12px 12px 0;border-bottom:1px solid color-mix(in srgb,var(--ink) 18%,transparent)}
td:first-child{width:30%}
details{border-bottom:1px solid color-mix(in srgb,var(--ink) 25%,transparent);padding:14px 0}
details:first-of-type{margin-top:32px;border-top:1px solid var(--ink)}
summary{cursor:pointer;font-size:20px;line-height:1.25}
details p{margin:12px 0 4px;max-width:40em}
.btn{display:inline-block;background:var(--ink);color:var(--paper);padding:14px 22px;text-decoration:none;border-radius:4px}
.btn:hover{background:var(--blue);color:var(--paper)}
.next{display:flex;justify-content:space-between;gap:24px;margin-top:64px;padding-top:16px;border-top:1px solid var(--ink)}
footer{padding:24px 48px 40px;color:var(--muted);font-size:14px}
@media (max-width:860px){.wrap{display:block}nav{position:static;height:auto;border-right:0;border-bottom:1px solid var(--ink);padding:20px}.brand{font-size:36px}.sub{margin-bottom:12px}nav ol{display:flex;flex-wrap:wrap;gap:0 18px}nav li a{border:0;padding:4px 0}.band{padding:36px 20px 28px}main{padding:8px 20px 56px}footer{padding:20px}td:first-child{width:38%}}
"""

TPL = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Orme theme documentation</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/docs.css">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<div class="wrap">
<nav aria-label="Documentation">
<a class="brand" href="index.html">Orme</a>
<p class="sub">Theme documentation, version 1.0.0</p>
<ol>
{nav}
</ol>
</nav>
<div>
<header class="band" style="--c:{color}">
<div class="no">Nº {num} of {total}</div>
<h1>{title}</h1>
<p class="lead">{lead}</p>
</header>
<main id="content">
{body}
<div class="next">{prev}{next}</div>
</main>
<footer>Orme is a Shopify theme by Webesencia. <a href="support.html">Support</a></footer>
</div>
</div>
</body>
</html>
"""


def fname(slug):
    return slug + ".html"


os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
with open(os.path.join(OUT, "assets", "docs.css"), "w", encoding="utf-8") as f:
    f.write(CSS.strip() + "\n")

total = len(PAGES)
for i, p in enumerate(PAGES):
    nav = "\n".join(
        '<li><a href="%s"%s><span>%02d</span>%s</a></li>'
        % (fname(q["slug"]), ' aria-current="page"' if q is p else "", j + 1, q["title"])
        for j, q in enumerate(PAGES)
    )
    prev = '<a href="%s">Previous: %s</a>' % (fname(PAGES[i - 1]["slug"]), PAGES[i - 1]["title"]) if i else "<span></span>"
    nxt = '<a href="%s">Next: %s</a>' % (fname(PAGES[i + 1]["slug"]), PAGES[i + 1]["title"]) if i + 1 < total else "<span></span>"
    out = TPL.format(
        title=p["title"], desc=html.escape(p["lead"], quote=True), nav=nav, color=COLORS[i % len(COLORS)],
        num="%02d" % (i + 1), total="%02d" % total, lead=p["lead"], body=p["body"].strip(), prev=prev, next=nxt,
    )
    with open(os.path.join(OUT, fname(p["slug"])), "w", encoding="utf-8") as f:
        f.write(out)

with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
    f.write(TPL.format(
        title="Page not found", desc="Page not found", nav="\n".join(
            '<li><a href="/%s"><span>%02d</span>%s</a></li>' % (fname(q["slug"]), j + 1, q["title"]) for j, q in enumerate(PAGES)),
        color=COLORS[0], num="00", total="%02d" % total, lead="This page is not in the catalog.",
        body='<p><a class="btn" href="/index.html">Back to the documentation</a></p>', prev="<span></span>", next="<span></span>",
    ).replace('href="assets/docs.css"', 'href="/assets/docs.css"').replace('href="index.html"', 'href="/index.html"').replace('href="support.html"', 'href="/support.html"'))

with open(os.path.join(OUT, "CNAME"), "w") as f:
    f.write("orme.webesencia.com\n")
with open(os.path.join(OUT, ".nojekyll"), "w") as f:
    f.write("")
with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8") as f:
    f.write("# Orme theme documentation\n\nStatic site served by GitHub Pages at https://orme.webesencia.com/.\n\nThe pages are generated by `_tools/build.py`: edit the content there, then run `python3 _tools/build.py .` from the root of the repository.\n")
print("built", total, "pages")
