import "@fontsource-variable/inter/index.css";
import "../ui/studio.css";
import Shell from "../ui/Shell";
export const metadata = { title: "MC STAP 1" };
export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <Shell>{children}</Shell>
      </body>
    </html>
  );
}
