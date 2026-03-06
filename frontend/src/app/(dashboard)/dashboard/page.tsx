// TODO: replace placeholder data with real data fetching via getExpenses()
export default function DashboardPage() {
  const placeholderRows = [
    { date: "2026-03-01", description: "Coffee", amount: "4.50", currency: "USD", category: "Food", country: "US" },
    { date: "2026-03-03", description: "Metro ticket", amount: "2.10", currency: "EUR", category: "Transport", country: "DE" },
    { date: "2026-03-05", description: "Hostel", amount: "28.00", currency: "EUR", category: "Accommodation", country: "CZ" },
  ];

  return (
    <div>
      <h1 className="mb-6 text-2xl font-bold text-gray-900">Dashboard</h1>

      <div className="overflow-hidden rounded-xl border border-gray-200 bg-white shadow-sm">
        <table className="min-w-full divide-y divide-gray-200">
          <thead className="bg-gray-50">
            <tr>
              {["Date", "Description", "Amount", "Currency", "Category", "Country"].map(
                (col) => (
                  <th
                    key={col}
                    className="px-4 py-3 text-left text-xs font-medium uppercase tracking-wide text-gray-500"
                  >
                    {col}
                  </th>
                )
              )}
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-100 bg-white">
            {placeholderRows.map((row, i) => (
              <tr key={i} className="hover:bg-gray-50">
                <td className="whitespace-nowrap px-4 py-3 text-sm text-gray-700">{row.date}</td>
                <td className="px-4 py-3 text-sm text-gray-700">{row.description}</td>
                <td className="px-4 py-3 text-sm text-gray-700">{row.amount}</td>
                <td className="px-4 py-3 text-sm text-gray-700">{row.currency}</td>
                <td className="px-4 py-3 text-sm text-gray-700">{row.category}</td>
                <td className="px-4 py-3 text-sm text-gray-700">{row.country}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
