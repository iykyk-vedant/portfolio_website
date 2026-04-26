type ContainerProps = {
  children: React.ReactNode;
  className?: string;
  as?: React.ElementType;
  id?: string;
};

export default function Container({
  children,
  className = "",
  as: Component = "div",
  id,
}: ContainerProps) {
  return (
    <Component
      id={id}
      className={`mx-auto w-full max-w-[1200px] px-6 md:px-16 ${className}`}
    >
      {children}
    </Component>
  );
}
