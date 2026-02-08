export default function TaskSkeleton() {
  return (
    <div className="py-4 flex items-center justify-between animate-pulse">
      <div className="flex items-center">
        <div className="h-5 w-5 bg-gray-200 rounded mr-3"></div>
        <div className="h-5 bg-gray-200 rounded flex-1"></div>
      </div>
      <div className="h-8 w-16 bg-gray-200 rounded-md"></div>
    </div>
  )
}