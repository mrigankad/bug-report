# Checkout: discount code ignored when cart has two items

## Environment
- App version: 4.12.0 (build 881)
- Platform: web, Chrome 131 on Windows 11
- Account: guest checkout, store region EU
- Cart: blue jacket (size M) and grey scarf

## Steps to reproduce
1. Open the store home page in a new private window.
2. Add the blue jacket (size M) and the grey scarf to the cart.
3. Open the cart and enter SPRING15 in the discount field.
4. Click Apply.
5. Continue to the payment step and read the order total.

## Expected result
The total drops by 15 percent to 88.40 EUR, and the cart shows a SPRING15 discount line.

## Actual result
The total stays at 104.00 EUR, no discount line appears, and no error message is shown.

## Frequency
9 of 10 attempts failed. The same result happened on a second device.

## Severity
high
Reason: guests pay full price on every discounted order, and there is no workaround.

## Evidence
- Console log: checkout-console.txt, lines 40 to 52, shows a 422 response from the discount endpoint.
- Screen recording: checkout-apply.mp4, 40 seconds, covers steps 3 to 5.

## Suspected area
Discount validation when the cart holds more than one line item. Hypothesis only, not yet confirmed in code. A single-item cart with the same code should work; if it does not, rule this out.
