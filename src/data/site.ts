export const site = {
  name: "LUX Gin Bar & Distillery",
  tagline: "London Dry su misura · Ferrara",
  description:
    "Microdistilleria artigianale a Ferrara. Crea il tuo gin, scegli le botaniche, porta a casa una bottiglia che porta il tuo nome.",
  url: "https://www.luxdistillery.it",

  nap: {
    address: "Via Carlo Mayr 65",
    city: "44121 Ferrara",
    phone: "+39 392 199 6331",
    phoneRaw: "393921996331",
    email: "luxbar65@gmail.com",
    vatId: "02050050380",
    legal: "LUX di Saengwichien Patimai",
    mapUrl: "https://maps.app.goo.gl/1wfXr9KGa9P4RZWy5",
  },

  social: {
    instagram: "https://www.instagram.com/LUXGINBAR_DISTILLERY",
    whatsapp: "https://wa.me/393921996331",
  },

  nav: [
    { label: "Gin", href: "/gin" },
    { label: "Esperienza", href: "/esperienza" },
    { label: "Chi siamo", href: "/chi-siamo" },
    { label: "Contatti", href: "/#contatti" },
  ],
} as const;
