% MTH-301 U02/LAB-02 support
% Transfer function and unit-step response using core complex arithmetic.
% GNU Octave 11.3.0; no control/symbolic package required.

clear; close all; clc;

% y'' + 3y' + 2y = 2u(t), zero initial conditions.
% G(s) = Y(s)/U(s) = 2 / (s^2 + 3s + 2).
den = [1, 3, 2];
num = 2;
poles = roots(den);

fprintf("GNU Octave version: %s\n", version());
fprintf("Transfer function numerator: ");
disp(num);
fprintf("Transfer function denominator coefficients: ");
disp(den);
fprintf("Poles:\n");
disp(poles);

% Frequency response G(i*w); these are model values, not measurements.
omega = logspace(-2, 2, 300);
s = 1i .* omega;
G = num ./ (s.^2 + 3 .* s + 2);
magnitude = abs(G);
phase_deg = unwrap(angle(G)) .* 180 ./ pi;

figure;
subplot(2, 1, 1);
semilogx(omega, magnitude);
ylabel("|G(iw)|");
title("Analytical frequency response");
grid on;

subplot(2, 1, 2);
semilogx(omega, phase_deg);
xlabel("Angular frequency (rad/s)");
ylabel("Phase (degrees)");
grid on;

% Unit-step response: Y(s)=2/[s(s+1)(s+2)].
t = linspace(0, 8, 201)';
y_step = 1 - 2 .* exp(-t) + exp(-2 .* t);

fprintf("y_step(0) = %.12g (expected 0)\n", y_step(1));
fprintf("y_step(t=8) = %.12g (tends to 1)\n", y_step(end));

figure;
plot(t, y_step, "linewidth", 1.5);
xlabel("t");
ylabel("y(t)");
title("Unit-step response from inverse Laplace transform");
grid on;

% Poles at -1 and -2 lie in the left half-plane, so this
% finite-dimensional continuous-time LTI model is asymptotically stable.
