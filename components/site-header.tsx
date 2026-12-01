"use client";
import Link from "next/link";
import {useEffect,useRef,useState} from "react";
import {usePathname} from "next/navigation";
import {Menu,X,Search,ArrowUpRight} from "lucide-react";
import {Theme} from "./theme";
const links=[["Archive","/#archive"],["Insights","/insights"],["Industry map","/graph"]];
export default function SiteHeader(){
const [open,setOpen]=useState(false);const path=usePathname();const toggle=useRef<HTMLButtonElement>(null);const root=useRef<HTMLElement>(null);
useEffect(()=>{if(!open)return;const key=(e:KeyboardEvent)=>{if(e.key==="Escape"){setOpen(false);toggle.current?.focus()}};const outside=(e:PointerEvent)=>{if(!root.current?.contains(e.target as Node))setOpen(false)};document.addEventListener("keydown",key);document.addEventListener("pointerdown",outside);return()=>{document.removeEventListener("keydown",key);document.removeEventListener("pointerdown",outside)}},[open]);
return <header ref={root} className="farm-nav refined-header"><Link className="brand" href="/" onClick={()=>setOpen(false)}><span className="sg-brandmark" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none"><path d="M4 5h16M4 12h10M4 19h5" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round"/></svg></span><span>Startup Graveyard<span className="brand-period">.</span></span></Link><nav id="site-navigation" aria-label="Main navigation" className={open?"nav-open":""}>{links.map(([label,href])=><Link key={href} href={href} aria-current={path===href?"page":undefined} onClick={()=>setOpen(false)}>{label}<ArrowUpRight className="mobile-nav-arrow" size={16} aria-hidden="true"/></Link>)}<Link className="mobile-search-link" href="/search" onClick={()=>setOpen(false)}>Search archive <Search size={16}/></Link></nav><div className="header-actions"><Link className="header-search" href="/search" aria-label="Search archive"><Search size={19}/></Link><Theme/><button ref={toggle} type="button" className="mobile-menu" aria-label={open?"Close menu":"Open menu"} aria-controls="site-navigation" aria-expanded={open} onClick={()=>setOpen(v=>!v)}>{open?<X size={21}/>:<Menu size={21}/>}</button></div></header>}
