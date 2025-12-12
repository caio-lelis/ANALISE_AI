// src/components/ui/button.jsx
export function Button({ children, className = '', variant = 'default', size = 'md', ...props }) {
  const base = 'inline-flex items-center justify-center rounded-md transition';
  const variants = {
    default: 'bg-blue-600 text-white hover:bg-blue-700',
    ghost: 'bg-transparent hover:bg-slate-100',
    outline: 'border border-slate-300 hover:bg-slate-50',
  };
  const sizes = {
    md: 'px-4 py-2 text-sm',
    icon: 'p-2',
  };
  return (
    <button className={`${base} ${variants[variant]} ${sizes[size]} ${className}`} {...props}>
      {children}
    </button>
  );
}
