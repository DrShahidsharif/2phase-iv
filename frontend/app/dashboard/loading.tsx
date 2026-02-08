export default function DashboardLoading() {
  return (
    <div className="animate-pulse space-y-4">
      {/* Add task form skeleton */}
      <div className="h-10 bg-gray-200 rounded-md mb-6"></div>

      {/* Task list skeleton */}
      {[...Array(5)].map((_, idx) => (
        <div key={idx} className="flex items-center justify-between py-4">
          <div className="flex items-center">
            <div className="h-5 w-5 bg-gray-200 rounded mr-3"></div>
            <div className="h-5 bg-gray-200 rounded flex-1"></div>
          </div>
          <div className="h-8 w-16 bg-gray-200 rounded-md"></div>
        </div>
      ))}
    </div>
  )
}