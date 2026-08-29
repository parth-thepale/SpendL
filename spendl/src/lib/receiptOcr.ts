import { createWorker } from 'tesseract.js';

export type ReceiptDetails = { name: string; amount: string; category: string; date: string; notes: string };

const categoryKeywords: Record<string, string[]> = {
  Food: ['restaurant', 'cafe', 'coffee', 'pizza', 'food', 'zomato', 'swiggy', 'bakery'],
  Transport: ['uber', 'ola', 'taxi', 'metro', 'fuel', 'petrol', 'diesel', 'parking'],
  Shopping: ['store', 'mart', 'mall', 'fashion', 'amazon', 'flipkart'],
  Bills: ['electricity', 'water', 'internet', 'mobile', 'recharge', 'utility'],
  Health: ['pharmacy', 'hospital', 'clinic', 'medical'],
  Entertainment: ['cinema', 'movie', 'netflix', 'spotify'],
  Education: ['school', 'course', 'tuition', 'book'],
};

function inferCategory(text: string): string {
  const normalized = text.toLowerCase();
  for (const [category, keywords] of Object.entries(categoryKeywords)) if (keywords.some((keyword) => normalized.includes(keyword))) return category;
  return 'Other';
}

function parseAmount(text: string): string {
  const totalLine = text.split(/\r?\n/).find((line) => /(?:grand\s*)?total|amount\s*due|net\s*payable|balance\s*due/i.test(line));
  const matches = [...(totalLine || text).matchAll(/(?:₹|rs\.?|inr)?\s*([0-9]{1,7}(?:,[0-9]{3})*(?:\.\d{1,2})?)/gi)].map((match) => Number(match[1].replace(/,/g, ''))).filter((value) => value > 0 && value < 10_000_000);
  return matches.length ? Math.max(...matches).toFixed(2) : '';
}

function parseDate(text: string): string {
  const iso = text.match(/\b(20\d{2})[-/.](0?[1-9]|1[0-2])[-/.]([0-2]?\d|3[01])\b/);
  if (iso) return `${iso[1]}-${iso[2].padStart(2, '0')}-${iso[3].padStart(2, '0')}`;
  const local = text.match(/\b([0-2]?\d|3[01])[-/.](0?[1-9]|1[0-2])[-/.](20\d{2})\b/);
  return local ? `${local[3]}-${local[2].padStart(2, '0')}-${local[1].padStart(2, '0')}` : '';
}

function parseMerchant(text: string): string {
  const ignored = /^(tax invoice|invoice|receipt|bill|cash memo|gstin|phone|tel|date|time|total|subtotal)/i;
  return text.split(/\r?\n/).map((line) => line.trim()).find((line) => line.length >= 3 && !ignored.test(line)) || '';
}

export async function recognizeReceipt(file: File): Promise<ReceiptDetails> {
  const worker = await createWorker('eng');
  try {
    const { data } = await worker.recognize(file);
    const text = data.text.replace(/\u0000/g, '').trim();
    return { name: parseMerchant(text), amount: parseAmount(text), category: inferCategory(text), date: parseDate(text), notes: text ? `Receipt scanned with OCR.\n${text.slice(0, 1000)}` : '' };
  } finally {
    await worker.terminate();
  }
}
