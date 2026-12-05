% MTH-301 LAB-02
% Linear state-space response and eigenstructure.
% GNU Octave 11.3.0; core functions only.

clear; close all; clc;

% y'' + 3y' + 2y = 0, with x1=y and x2=y'.
A = [0, 1; -2, -3];
rhs = @(t, x) A * x;
x0 = [1; 0];
tspan = linspace(0, 5, 201)';
opts = odeset("RelTol", 1e-9, "AbsTol", 1e-11);

[t_num, X] = ode45(rhs, tspan, x0, opts);

lambda = eig(A);
x1_exact = 2 .* exp(-t_num) - exp(-2 .* t_num);
x2_exact = -2 .* exp(-t_num) + 2 .* exp(-2 .* t_num);
X_exact = [x1_exact, x2_exact];
max_error = max(max(abs(X - X_exact)));

fprintf("GNU Octave version: %s\n", version());
fprintf("Eigenvalues of A:\n");
disp(lambda);
fprintf("Maximum absolute state error: %.12g\n", max_error);

figure;
plot(t_num, X(:, 1), "b-", t_num, X_exact(:, 1), "k--", ...
     t_num, X(:, 2), "r-", t_num, X_exact(:, 2), "g--");
xlabel("t");
ylabel("State");
title("Numerical and analytical state response");
legend("x1 numeric", "x1 exact", "x2 numeric", "x2 exact");
grid on;

figure;
plot(X(:, 1), X(:, 2), "b-", "linewidth", 1.5);
xlabel("x1 = y");
ylabel("x2 = y'");
title("Phase-plane trajectory for the zero-input system");
grid on;

% The eigenvalues -1 and -2 have negative real parts;
% the origin of this linear system is asymptotically stable.
