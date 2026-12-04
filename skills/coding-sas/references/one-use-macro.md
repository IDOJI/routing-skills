# Compare a one-use macro with open code

Suppose a job computes one summary and the macro has no other callers or interface requirements. Keep the calls, procedure options, and output variable definitions equivalent. Separate output names here allow both versions to run in the same session.

## Baseline

```sas
%macro summarize(input=, output=, measure=);
    proc means data=&input noprint;
        var &measure;
        output out=&output mean=mean_value std=standard_deviation;
    run;
%mend summarize;

%summarize(input=sashelp.class, output=work.summary_before, measure=age);
```

## Candidate

```sas
proc means data=sashelp.class noprint;
    var age;
    output out=work.summary_after mean=mean_value std=standard_deviation;
run;
```

## Check

```sas
proc compare base=work.summary_before compare=work.summary_after method=exact;
run;
%put NOTE: PROC COMPARE SYSINFO=&sysinfo;
```

Inspect the log for both runs and the comparison, including differences in attributes and observation counts. Read the comparison status immediately after the procedure. For this deterministic example expect the same statistics, including the generated count and type variables. In a larger analysis compare rows on verified keys and use a numerical tolerance only when justified by the analysis. Keep the original output name at the production entry point after verification.
