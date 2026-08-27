import { HttpInterceptorFn, HttpClient } from '@angular/common/http';
import { inject, Injectable } from '@angular/core';
import { Observable } from 'rxjs';

export const API = 'http://localhost:8000/api';
export const authHeaderInterceptor: HttpInterceptorFn = (req, next) => {
  const user = localStorage.getItem('factoryiq_user') ?? 'demo@aerotech.example';
  return next(req.clone({ setHeaders: { 'X-Demo-User': user } }));
};

@Injectable({providedIn: 'root'})
export class ApiService {
  private readonly http = inject(HttpClient);
  get<T>(path: string): Observable<T> { return this.http.get<T>(`${API}${path}`); }
}
