import type { AppProps } from "next/app";
import "@fontsource-variable/inter/index.css";
import "../ui/studio.css";
import Shell from "../ui/Shell";
export default function App({ Component, pageProps }: AppProps) {
  return (
    <Shell>
      <Component {...pageProps} />
    </Shell>
  );
}
