% MTH-301 LAB-01
% Scalar ODE: Euler stability and ode45 comparison.
% GNU Octave 11.3.0; core functions only.

clear; close all; clc;

% Model: y' = -2y, y(0) = 1; exact solution y(t) = exp(-2t).
rhs = @(t, y) -2 .* y;
tspan = linspace(0, 2, 81)';
opts = odeset("RelTol", 1e-8, "AbsTol", 1e-10);

[t_num, y_num] = ode45(rhs, tspan, 1, opts);
y_exact = exp(-2 .* t_num);
max_abs_error = max(abs(y_num - y_exact));

fprintf("GNU Octave version: %s\n", version());
fprintf("ode45 output points: %d\n", length(t_num));
fprintf("Maximum absolute error on output grid: %.12g\n", max_abs_error);

% Explicit Euler: y(n+1) = (1 - 2h)y(n).
% For this scalar test equation, stability requires |1 - 2h| < 1,
% hence 0 < h < 1.
h_values = [0.25, 0.75, 1.25];
nsteps = 8;
euler_end = zeros(length(h_values), 1);
exact_end = zeros(length(h_values), 1);
euler_error = zeros(length(h_values), 1);

figure;
plot(t_num, y_exact, "k-", "linewidth", 2);
hold on;
plot(t_num, y_num, "b--", "linewidth", 1.5);

for j = 1:length(h_values)
  h = h_values(j);
  te = (0:nsteps)' .* h;
  ye = zeros(nsteps + 1, 1);
  ye(1) = 1;

  for k = 1:nsteps
    ye(k + 1) = ye(k) + h .* rhs(te(k), ye(k));
  endfor

  euler_end(j) = ye(end);
  exact_end(j) = exp(-2 .* te(end));
  euler_error(j) = abs(euler_end(j) - exact_end(j));
  plot(te, ye, "o-");
endfor

xlabel("t");
ylabel("y(t)");
title("Euler step-size behaviour and ode45 reference");
legend("Exact", "ode45", "Euler h=0.25", "Euler h=0.75", ...
       "Euler h=1.25", "location", "northeast");
grid on;

fprintf("\nEuler comparison (8 steps per run)\n");
fprintf("h\tfinal t\tEuler value\tExact value\tAbsolute error\n");
for j = 1:length(h_values)
  fprintf("%.2f\t%.4f\t%.10g\t%.10g\t%.10g\n", ...
          h_values(j), nsteps*h_values(j), euler_end(j), ...
          exact_end(j), euler_error(j));
endfor

% h=0.25: monotone decay; h=0.75: alternating stable decay;
% h=1.25: amplification magnitude 1.5, so the Euler sequence is unstable.
