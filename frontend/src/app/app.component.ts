import { Component } from '@angular/core';
import { RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';

@Component({
  selector: 'fiq-root', standalone: true, imports: [RouterOutlet, RouterLink, RouterLinkActive],
  template: `
  <div class="app-shell">
    <aside class="sidebar">
      <div class="brand"><span class="brand-mark">F</span><div><strong>FactoryIQ</strong><small>OPERATIONS PORTAL</small></div></div>
      <div class="workspace-label">WORKSPACE</div>
      <nav>
        <a routerLink="/" routerLinkActive="active" [routerLinkActiveOptions]="{exact:true}"><span>◈</span> Dashboard</a>
        <a routerLink="/programs" routerLinkActive="active"><span>▦</span> Programs</a>
        <a href="#"><span>◫</span> Production <em>LIVE</em></a>
        <a href="#"><span>✓</span> Quality</a>
        <a href="#"><span>⌁</span> Supply Chain</a>
        <a href="#"><span>↻</span> Service</a>
        <a href="#"><span>▤</span> Documents</a>
        <a href="#"><span>◌</span> Analytics</a>
        <a href="#"><span>▧</span> Reports</a>
      </nav>
      <div class="workspace-label admin-label">ADMINISTRATION</div>
      <nav><a href="#"><span>♙</span> Users</a><a href="#"><span>⚙</span> Settings</a></nav>
      <div class="sidebar-footer"><div class="avatar">MC</div><div><strong>Maya Chen</strong><small>Customer Program Manager</small></div><span>⌄</span></div>
    </aside>
    <main class="main"><header><div class="crumb"><span>FactoryIQ</span><b>/</b><strong>{{ title }}</strong></div><div class="header-actions"><div class="search">⌕ <span>Search programs, orders, NCRs...</span><kbd>⌘ K</kbd></div><button class="icon-button">♧<i></i></button><div class="user-chip"><div class="avatar small">MC</div><span>AeroTech Systems</span>⌄</div></div></header><section class="content"><router-outlet /></section></main>
  </div>`,
  styles: [`.app-shell{display:flex;min-height:100vh}.sidebar{width:252px;background:#0b1830;color:#b7c2d6;padding:24px 14px 16px;display:flex;flex-direction:column}.brand{display:flex;align-items:center;gap:11px;padding:0 10px 32px;color:#fff}.brand-mark{width:32px;height:32px;background:#2e7cf6;border-radius:9px;display:grid;place-items:center;font-weight:800;font-size:20px}.brand strong{display:block;font-size:17px;letter-spacing:.3px}.brand small,.sidebar small{display:block;font-size:9px;letter-spacing:1.3px;color:#7686a1;margin-top:3px}.workspace-label{font-size:10px;letter-spacing:1.4px;color:#637390;padding:0 12px 10px}.admin-label{margin-top:27px}nav{display:grid;gap:4px}nav a{height:41px;display:flex;align-items:center;gap:13px;padding:0 12px;border-radius:7px;color:#aab8d0;text-decoration:none;font-size:13px}nav a span{font-size:18px;width:18px;text-align:center;color:#7890b4}nav a:hover,nav a.active{background:#172b4c;color:#fff}nav a.active span{color:#52a1ff}nav em{font-style:normal;font-size:8px;color:#55d69b;background:#153c3e;padding:3px 5px;border-radius:3px;margin-left:auto}.sidebar-footer{margin-top:auto;border-top:1px solid #203351;padding:17px 8px 0;display:flex;align-items:center;gap:9px;font-size:11px}.sidebar-footer strong{display:block;color:#fff;font-size:12px}.sidebar-footer>span{margin-left:auto}.avatar{width:30px;height:30px;border-radius:50%;background:#dceafe;color:#235db4;display:grid;place-items:center;font-weight:700;font-size:10px}.main{flex:1;background:#f5f7fa;min-width:0}header{height:72px;background:#fff;border-bottom:1px solid #e5eaf1;display:flex;align-items:center;justify-content:space-between;padding:0 34px}.crumb{display:flex;gap:10px;align-items:center;font-size:13px}.crumb span{color:#8d9ab0}.crumb b{font-weight:400;color:#c0c8d4}.crumb strong{color:#23324a}.header-actions{display:flex;align-items:center;gap:20px}.search{width:260px;border:1px solid #e1e7ef;border-radius:6px;height:35px;display:flex;align-items:center;gap:8px;padding:0 10px;color:#9aa7b9;font-size:14px}.search span{font-size:11px;flex:1}.search kbd{font-size:9px;background:#f2f4f7;padding:3px 5px;border-radius:3px}.icon-button{border:0;background:none;font-size:20px;color:#6b7b93;position:relative}.icon-button i{position:absolute;top:0;right:0;width:6px;height:6px;border-radius:50%;background:#f05d5e}.user-chip{display:flex;gap:8px;align-items:center;font-size:12px;color:#34435a}.small{width:26px;height:26px}.content{padding:30px 36px 50px;max-width:1500px;margin:auto}@media(max-width:850px){.sidebar{width:68px;padding:20px 8px}.brand div,.workspace-label,.sidebar nav a:not(.active)::after,.sidebar nav a em,.sidebar-footer div:not(.avatar),.sidebar-footer>span{display:none}.brand{padding:0 10px 30px}.sidebar nav a{justify-content:center;padding:0}.main header{padding:0 18px}.header-actions .search,.user-chip span{display:none}.content{padding:22px 16px}}`]
})
export class AppComponent { title = 'Executive Dashboard'; }
