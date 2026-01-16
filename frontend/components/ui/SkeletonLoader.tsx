// frontend/components/ui/SkeletonLoader.tsx
// Skeleton loader component for better UX

interface SkeletonLoaderProps {
  className?: string;
  count?: number;
}

export default function SkeletonLoader({ className = '', count = 1 }: SkeletonLoaderProps) {
  const skeletons = Array.from({ length: count }, (_, index) => (
    <div
      key={index}
      className={`animate-pulse bg-gray-200 rounded-md ${className}`}
    />
  ));

  return <>{skeletons}</>;
}