% Regenerate the Age and Post-assessment columns of S1 Data (pone.0294421.s001.xls, sheet
% "Systematic Thinking Assesment") of Li et al. (2023), PLOS ONE 18(11), e0294421, and compare
% every cell with the published value. Runs in MATLAB and in GNU Octave.
%
% In MATLAB this is the recipe (two programs, each seeded with rng(0)):
%   rng(0); randn(774,1);   Age = 20.5 + 0.59*randn(387,1);            % 1 decimal
%   rng(0); randn(202,1);   Post_mech = 3.39 + 0.25*randn(202,1);      % 2 decimals
%           randn(404,1);   Post_elec = 3.53 + 0.25*randn(185,1);
% Both programs read the same stream: randn values 1-1200 of rng(0). The script draws it once.
% Octave's randn uses a different transform from MATLAB's, so under Octave the values are read
% from matlab_randn_seed0.csv (exported from MATLAB R2026b). Ten Post-assessment cells (Sample No.
% 36, 56, 95, 98, 137, 218, 234, 240, 283, 384) are not claimed; each is the generated value plus
% a constant (0.6, 0.7 or 1.0).

e = dlmread('matlab_randn_seed0.csv', ',', 1, 0);
if exist('OCTAVE_VERSION', 'builtin')
  z = e(:, 2);
  src = 'Octave: randn values read from matlab_randn_seed0.csv';
else
  rng(0);
  z = randn(1200, 1);
  fprintf('MATLAB randn equals matlab_randn_seed0.csv values 1-1200: %d\n', isequal(z, e(:, 2)));
  src = 'MATLAB: rng(0); randn';
end

age_g  = 20.5 + 0.59 * z(775:1161);                                  % after 774 draws
post_g = [3.39 + 0.25 * z(203:404); 3.53 + 0.25 * z(809:993)];       % after 202 and 808 draws

fid = fopen('systematic_thinking_assessment.csv', 'r');
fgetl(fid);
age_p = zeros(387, 1); post_p = zeros(387, 1);
for i = 1:387
  f = strsplit(fgetl(fid), ',');
  age_p(i) = str2double(f{7});
  post_p(i) = str2double(f{9});
end
fclose(fid);

unmatched = [36 56 95 98 137 218 234 240 283 384];
age_ok = abs(round(10 * age_g) / 10 - age_p) < 1e-9;
post_ok = abs(round(100 * post_g) / 100 - post_p) < 1e-9;
claimed = true(387, 1); claimed(unmatched) = false;
fprintf('Age: %d of 387 cells reproduced\n', nnz(age_ok));
fprintf('Post-assessment: %d of 387 cells reproduced; the %d unclaimed cells all differ: %d\n', ...
        nnz(post_ok), numel(unmatched), all(~post_ok(unmatched)));
fprintf('(%s)\n', src);
n = nnz(age_ok) + nnz(post_ok(claimed));
fprintf('\n%d of %d claimed cells (Age 387; Post-assessment 377, ten cells not claimed) reproduced at the printed precision.\n', n, 387 + nnz(claimed));
