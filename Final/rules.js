(function(root){
  const STOCK = Object.freeze({ PEN: 12, NOTEBOOK: 5, FOLDER: 0 });
  const messages = Object.freeze({ INVALID_ITEM:'Select a known item.', INVALID_QUANTITY:'Enter a whole quantity from 1 to 100.', INSUFFICIENT:'Not enough stock.', AVAILABLE:'Requested quantity is available.', ERROR:'Check failed. Try again.' });
  function validate(item, quantity) {
    if (typeof item !== 'string' || !Object.hasOwn(STOCK,item)) return 'INVALID_ITEM';
    if (typeof quantity !== 'number' || !Number.isInteger(quantity) || quantity < 1 || quantity > 100) return 'INVALID_QUANTITY';
    return null;
  }
  function check(item, quantity) {
    const error = validate(item, quantity);
    const reason = error || (quantity > STOCK[item] ? 'INSUFFICIENT' : 'AVAILABLE');
    return { available: reason === 'AVAILABLE', reason, message: messages[reason] };
  }
  const api = { STOCK, validate, check, messages };
  if (typeof module !== 'undefined') module.exports = api; else root.Inventory = api;
})(typeof globalThis === 'undefined' ? this : globalThis);
