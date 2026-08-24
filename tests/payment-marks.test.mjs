import assert from "node:assert/strict";
import test from "node:test";
import { readFile } from "node:fs/promises";

const paymentMarksPath = "src/components/payment/PaymentMarks.tsx";

test("provides a labelled, accessible set of accepted payment marks", async () => {
  const source = await readFile(paymentMarksPath, "utf8");

  assert.match(source, /aria-label="Accepted payment methods"/);
  assert.match(source, /ACCEPTED PAYMENTS/);

  for (const method of ["Visa", "Mastercard", "American Express", "PayPal", "Apple Pay"]) {
    assert.match(source, new RegExp(`label: "${method}"`));
  }

  assert.match(source, /title=\{label\}/);
  assert.match(source, /react-icons\/si/);
  assert.match(source, /SiVisa/);
  assert.match(source, /SiMastercard/);
  assert.match(source, /SiAmericanexpress/);
  assert.match(source, /SiPaypal/);
  assert.match(source, /SiApplepay/);
  assert.doesNotMatch(source, /FaCc/);
  assert.match(source, /h-\[18px\] w-auto/);
  assert.doesNotMatch(source, /border-steel\/30/);
  assert.doesNotMatch(source, /bg-matte-black/);
});

test("uses the shared payment marks in the footer and checkout", async () => {
  const footer = await readFile("src/components/layout/Footer.tsx", "utf8");
  assert.match(footer, /<PaymentMarks showLabel/);

  for (const file of ["src/app/checkout/page.tsx"]) {
    const source = await readFile(file, "utf8");
    assert.match(source, /<PaymentMarks/);
  }
});
