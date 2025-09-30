import React, { useState } from 'react'

interface AccountEntry {
  accountCode?: string
  accountName: string
  debitAmount?: number
  creditAmount?: number
}

interface TrialBalanceData {
  companyName: string
  periodStart: string
  periodEnd: string
  accounts: AccountEntry[]
}

export const ManualTrialBalanceEntry: React.FC = () => {
  const [formData, setFormData] = useState<TrialBalanceData>({
    companyName: '',
    periodStart: '',
    periodEnd: '',
    accounts: [{ accountName: '', debitAmount: undefined, creditAmount: undefined }]
  })
  
  const [totals, setTotals] = useState({ debits: 0, credits: 0 })
  const [isBalanced, setIsBalanced] = useState(false)

  // Calculate totals and validate balance (Constitutional requirement)
  const calculateTotals = (accounts: AccountEntry[]) => {
    const debits = accounts.reduce((sum, acc) => sum + (acc.debitAmount || 0), 0)
    const credits = accounts.reduce((sum, acc) => sum + (acc.creditAmount || 0), 0)
    
    setTotals({ debits, credits })
    setIsBalanced(debits === credits && debits > 0)
    
    return { debits, credits, isBalanced: debits === credits && debits > 0 }
  }

  const addAccount = () => {
    setFormData(prev => ({
      ...prev,
      accounts: [...prev.accounts, { accountName: '', debitAmount: undefined, creditAmount: undefined }]
    }))
  }

  const updateAccount = (index: number, field: keyof AccountEntry, value: string | number) => {
    const updatedAccounts = [...formData.accounts]
    
    if (field === 'debitAmount' || field === 'creditAmount') {
      const numValue = value === '' ? undefined : Number(value)
      updatedAccounts[index] = { ...updatedAccounts[index], [field]: numValue }
      
      // Clear opposite balance type (Constitutional requirement: either DR or CR, not both)
      if (field === 'debitAmount' && numValue && numValue > 0) {
        updatedAccounts[index].creditAmount = undefined
      } else if (field === 'creditAmount' && numValue && numValue > 0) {
        updatedAccounts[index].debitAmount = undefined
      }
    } else {
      updatedAccounts[index] = { ...updatedAccounts[index], [field]: value }
    }
    
    setFormData(prev => ({ ...prev, accounts: updatedAccounts }))
    calculateTotals(updatedAccounts)
  }

  const removeAccount = (index: number) => {
    if (formData.accounts.length > 1) {
      const updatedAccounts = formData.accounts.filter((_, i) => i !== index)
      setFormData(prev => ({ ...prev, accounts: updatedAccounts }))
      calculateTotals(updatedAccounts)
    }
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    
    if (!isBalanced) {
      alert('Trial balance must be balanced (Σ(DR) = Σ(CR))')
      return
    }

    try {
      // Constitutional requirement: Professional verification (mock for demo)
      const response = await fetch('/api/trial-balance/manual', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': 'Bearer mock-jwt-token' // TODO: Implement real authentication
        },
        body: JSON.stringify({
          company_name: formData.companyName,
          period_start: formData.periodStart,
          period_end: formData.periodEnd,
          accounts: formData.accounts.filter(acc => acc.accountName.trim() !== '')
        })
      })

      if (response.ok) {
        const result = await response.json()
        alert(`Trial balance created successfully! ID: ${result.id}`)
        // Reset form or navigate to next step
      } else {
        const error = await response.json()
        alert(`Error: ${error.detail}`)
      }
    } catch (err) {
      alert(`Network error: ${err}`)
    }
  }

  return (
    <div className="max-w-4xl mx-auto p-6 bg-white rounded-lg shadow-lg">
      <h2 className="text-2xl font-bold mb-6 text-gray-800">
        Manual Trial Balance Entry
      </h2>
      
      <form onSubmit={handleSubmit} className="space-y-6">
        {/* Company Information */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Company Name *
            </label>
            <input
              type="text"
              value={formData.companyName}
              onChange={(e) => setFormData(prev => ({ ...prev, companyName: e.target.value }))}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              required
            />
          </div>
          
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Period Start *
            </label>
            <input
              type="date"
              value={formData.periodStart}
              onChange={(e) => setFormData(prev => ({ ...prev, periodStart: e.target.value }))}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              required
            />
          </div>
          
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Period End *
            </label>
            <input
              type="date"
              value={formData.periodEnd}
              onChange={(e) => setFormData(prev => ({ ...prev, periodEnd: e.target.value }))}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              required
            />
          </div>
        </div>

        {/* Accounts Table */}
        <div className="overflow-x-auto">
          <table className="w-full border border-gray-300">
            <thead className="bg-gray-50">
              <tr>
                <th className="px-4 py-2 text-left text-sm font-medium text-gray-700 border-b">
                  Account Code
                </th>
                <th className="px-4 py-2 text-left text-sm font-medium text-gray-700 border-b">
                  Account Name *
                </th>
                <th className="px-4 py-2 text-left text-sm font-medium text-gray-700 border-b">
                  Debit Amount
                </th>
                <th className="px-4 py-2 text-left text-sm font-medium text-gray-700 border-b">
                  Credit Amount
                </th>
                <th className="px-4 py-2 text-left text-sm font-medium text-gray-700 border-b">
                  Actions
                </th>
              </tr>
            </thead>
            <tbody>
              {formData.accounts.map((account, index) => (
                <tr key={index} className="border-b">
                  <td className="px-4 py-2">
                    <input
                      type="text"
                      value={account.accountCode || ''}
                      onChange={(e) => updateAccount(index, 'accountCode', e.target.value)}
                      className="w-full px-2 py-1 border border-gray-300 rounded text-sm"
                      placeholder="Optional"
                    />
                  </td>
                  <td className="px-4 py-2">
                    <input
                      type="text"
                      value={account.accountName}
                      onChange={(e) => updateAccount(index, 'accountName', e.target.value)}
                      className="w-full px-2 py-1 border border-gray-300 rounded text-sm"
                      placeholder="Account name"
                      required
                    />
                  </td>
                  <td className="px-4 py-2">
                    <input
                      type="number"
                      step="0.01"
                      value={account.debitAmount || ''}
                      onChange={(e) => updateAccount(index, 'debitAmount', e.target.value)}
                      className="w-full px-2 py-1 border border-gray-300 rounded text-sm"
                      placeholder="0.00"
                    />
                  </td>
                  <td className="px-4 py-2">
                    <input
                      type="number"
                      step="0.01"
                      value={account.creditAmount || ''}
                      onChange={(e) => updateAccount(index, 'creditAmount', e.target.value)}
                      className="w-full px-2 py-1 border border-gray-300 rounded text-sm"
                      placeholder="0.00"
                    />
                  </td>
                  <td className="px-4 py-2">
                    <button
                      type="button"
                      onClick={() => removeAccount(index)}
                      className="text-red-600 hover:text-red-800 text-sm"
                      disabled={formData.accounts.length === 1}
                    >
                      Remove
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        {/* Add Account Button */}
        <div>
          <button
            type="button"
            onClick={addAccount}
            className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500"
          >
            Add Account
          </button>
        </div>

        {/* Balance Validation Display */}
        <div className="bg-gray-50 p-4 rounded-md">
          <div className="grid grid-cols-3 gap-4 text-center">
            <div>
              <div className="text-sm text-gray-600">Total Debits</div>
              <div className="text-lg font-bold text-blue-600">
                {totals.debits.toFixed(2)}
              </div>
            </div>
            <div>
              <div className="text-sm text-gray-600">Total Credits</div>
              <div className="text-lg font-bold text-green-600">
                {totals.credits.toFixed(2)}
              </div>
            </div>
            <div>
              <div className="text-sm text-gray-600">Status</div>
              <div className={`text-lg font-bold ${isBalanced ? 'text-green-600' : 'text-red-600'}`}>
                {isBalanced ? '✓ Balanced' : '✗ Unbalanced'}
              </div>
            </div>
          </div>
          {!isBalanced && totals.debits !== totals.credits && (
            <div className="mt-2 text-center text-red-600 text-sm">
              Difference: {Math.abs(totals.debits - totals.credits).toFixed(2)}
            </div>
          )}
        </div>

        {/* Submit Button */}
        <div className="flex justify-end">
          <button
            type="submit"
            disabled={!isBalanced || !formData.companyName || !formData.periodStart || !formData.periodEnd}
            className="px-6 py-3 bg-green-600 text-white rounded-md hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-green-500 disabled:bg-gray-400 disabled:cursor-not-allowed"
          >
            Create Trial Balance
          </button>
        </div>
      </form>
    </div>
  )
}

export default ManualTrialBalanceEntry
