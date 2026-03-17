'use client'

interface BookingSummaryProps {
  itemCount: number
  subtotal: number
  convenienceFee: number
  total: number
}

export const BookingSummary = ({
  itemCount,
  subtotal,
  convenienceFee,
  total,
}: BookingSummaryProps) => {
  return (
    <div className="rounded-2xl border border-neutral-200 bg-white p-4 shadow-sm">
      <h3 className="text-base font-semibold text-neutral-900">Price Summary</h3>

      <div className="mt-4 space-y-2 text-sm">
        <div className="flex items-center justify-between text-neutral-600">
          <span>{itemCount} session(s)</span>
          <span>${subtotal.toFixed(2)}</span>
        </div>
        <div className="flex items-center justify-between text-neutral-600">
          <span>Platform fee</span>
          <span>${convenienceFee.toFixed(2)}</span>
        </div>
      </div>

      <div className="mt-4 border-t border-neutral-200 pt-3 flex items-center justify-between">
        <span className="text-base font-semibold text-neutral-900">Total</span>
        <span className="text-lg font-semibold text-primary-700">${total.toFixed(2)}</span>
      </div>
    </div>
  )
}
