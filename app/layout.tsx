import type { Metadata } from "next"; import "./globals.css";
export const metadata: Metadata = {title:"Startup Graveyard — Dead startups. Living lessons.",description:"An editorial archive of startup shutdowns."};
export default function Layout({children}:{children:React.ReactNode}) {return <html lang="en"><body>{children}</body></html>}