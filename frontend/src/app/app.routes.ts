import { Routes } from '@angular/router';
import { DashboardComponent } from './pages/dashboard.component';
import { ProgramsComponent } from './pages/programs.component';
import { ProgramDetailComponent } from './pages/program-detail.component';
export const routes: Routes = [
  {path: '', component: DashboardComponent},
  {path: 'programs', component: ProgramsComponent},
  {path: 'programs/:id', component: ProgramDetailComponent},
  {path: '**', redirectTo: ''}
];
