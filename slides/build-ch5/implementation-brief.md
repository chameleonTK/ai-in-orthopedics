# Level 5 PROTOTYPE implementation

User asks separate slides/main-ch5.tex, preserving original slides/main.tex/main.pdf/archive AND the completed main-ch4 version. Baseline ORIGINAL main.tex. Replace ONLY original PDF pages54-60 (7frames), KEEP original pages52checkpoint and53tools. Insert ALL17 suppliedslides, including a new checkpoint as with the explicit scope selected by user for Chapter4. Result is92pages, newslides54-70; DEVELOP original61 becomes71. Ignore design page numbers. No extra slides or overall cover. User supplied design is the approved implementation outline; no further outline approval.

## Ownership and teamwork

Each medium-effort implementation agent owns ONE new file slides/assets/figures/prototype-ch5/slide-NN.tex. Include exactly one complete frame and speaker notes. Read your page spec at slides/build-ch5/spec-NN.md. The raw full request is slides/build-ch5/user-design.txt; design page number =52+NN. Do not edit shared components, original assets, other slides, assembled main-ch5 or main-ch4. You are not alone in the codebase: preserve other agents' work and existing comments/formatting verbatim. Do not spawn agents or compile full deck. Root integrates and compiles. A high-effort reviewer checks final content/style and fixes new files.

## Theme reuse

Read slides/main.tex preamble; slides/assets/figures/research/components.tex; research/page-22.tex for comparison table; ask-usecases-revised.tex for3x2; ask-findings-revised.tex for numerical evidence; automate-ch4/slide-03.tex for native loops. Reuse sldivider, research canvas, research card/text/small/heading/arrow, researchtakeaway and researchsources. Do NOT call researchnav (only RESEARCH section). No custom global classes. All regular titles use neighboring \fontsize{16}{18}\selectfont. May shorten titles while preserving meaning to avoid2+line headings. Body9/10.5, headings10/11.5; table8/9 matches existing. Do not shrink established fonts to force fit.

Canvas160x90mm. Existing research canvas uses page-southwest x/y=1mm and zero nodeinnersep. Maincontent x10..150, y26..68 (lower if2line title). Sourcebottom11.5, takeaway fixedbar17.5..22.5 (one line only), footerbelow8. Two-line titles must not touch body. No extra Researchnav; existing7levelfooter is automatic. Source macro researchsources produces visible small clickable publicsources, never cite internalreport in slidefooter. Speaker scripts and qualifiers can go in notes, essential endpoints/caveats remain visible. User explicitly says fulloutlines/scripts are design specs: only essential information visible, concise phrases.

Native editable tables and explicitly requested diagrams/mockups are allowed. Real product screenshots should be sourced, not fabricated as actual UI. Clearly label any illustrative interface or synthetic dataset. Reuse official existing logos in assets/logos/claude-slide.png,colab-slide.png,aistudio-slide.png,lovable-slide.png. Preserve proportions. Root is acquiring public Juno screenshots in thisnewassetfolder; slide09 builder can coordinate path with root.

## Content and evidence

Baseline 05-prototype/report/main.pdf (tex also available); extracted /private/tmp/ch5-report.txt. User public sources supplement report, especially /grill-me andJuno. Use public sources named in page spec, verify niche/current claims with browsing. Root checks central product/evidence sources and saves public-source-checks.md. Do not introduce claims of actual built/successfullytested/deployed scheduler or researchplatform; all proposed demos synthetic. Calendar intervals are userprovided examples, NOT clinical recommendations. Testmatrix icons show expectedbehavior, NOT passingtestruns. No booking/messages.

MedCalc2024 originaldataset1047instances/55tasks/bestbaseline50.9% (specific testedLLMclinicalcalculations, not currentcodingagent/app errorrate). PROMISpublishedlookup AdultPhysicalFunctionShortForm4av2.0 raw10 ->T34.4 SE2.3 interval29.9-38.9; not patientobservation/treatmentthreshold. Validate source exactversion, missingness/licensing; do not mixKOOSJRinstrument withPROMISnumbers. /grill-me is MattPocock thirdpartyskill requiringinstallation/configuration, not builtinClaudecommand and not clinicalcompletenessguarantee. Vibe coding definition supplied is simplified; do not imply verification may be skipped. Junofigures vendorreported2personteam/100000+onboarded users (no effectiveness/safety/regulatoryclaim), distinguish ClaudeCode usedtobuild from Claudemodels poweringapp.

Clinicalsoftware/IMDRF/FDA references are general evaluation principles, NOT a determination of Thai regulatoryrequirements. Keep functionalverification, analyticalvalidation, usability/security, clinicalassociation andclinicalvalidation distinct. Preserve user requestedopportunityfocus; do not restore additionaloldtopics simply because oldslidescontainedthem.

## Hand-off

Save your ONE file. Return concise notes: contentqualification, layout you used, sourceverification, any rootdependency. No wholedeckcompile. Root will handle full92pagecheck and untouchedfile/pixelcomparisons. If you need to shorten use-case cardheading, keep fullmeaning in notes. Beware Academiccommunication previously wrapped into body; use short labels. Beware reserved TikZforeach variable \next; choose a task-specific macro name.
