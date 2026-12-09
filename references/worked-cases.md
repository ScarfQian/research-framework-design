# Worked cases

## A handoff between dissertation chapters

李孥's 2024 doctoral dissertation at China University of Petroleum (Beijing), *中国天然气行业甲烷排放核算与减排优化策略研究*, studies methane accounting and mitigation in China's natural gas industry. The CNKI catalogue DOI is `10.27643/d.cnki.gsybu.2024.000133`. Figure 1.1 gives the author's technical roadmap on printed p. 17, PDF p. 29 in the version used here. The table reconstructs the chapter interfaces in words.

| Connection | A short label for the figure | How to establish the connection |
| --- | --- | --- |
| Chapter 2 → 3 | Basis for the source inventory | Figure 1.1 and §3.2.1 connect the identification of processes and equipment to the construction of the source inventory. See printed p. 34, PDF p. 46. |
| Chapter 3 → 4 | Baseline emissions of sources with available controls | §3.5 identifies the mitigation baseline. §4.2.3 selects process-venting sources with matching technologies and puts the data on annual per-well or per-station scales. In Eq. (4.1), $e_i$ is the emission of source $i$ before adopting the technology. See printed pp. 52, 59 and 67–69. |
| Chapter 4 → 5 | Upstream policy cap, 58% of baseline emissions | The mean remaining emissions after technology-only mitigation in §4.3.2 set the upper bound in the upstream policy model, $f_1(x)\leq0.58\sum_i e_i$. See Eq. (5.6) and its preceding paragraph, printed p. 92, PDF p. 104. |

**Drawing decision.** Put the question above four modules for source identification, accounting, technology choice and policy evaluation. Place the annual per-well and per-station scales next to technology choice. Place the 58% upper bound on the upstream policy branch. A generic arrow between chapter numbers would hide both the selection of sources and the scale conversion.

**Extraction decision.** An original crop of Figure 1.1 needs the chapter-to-chapter connections at the right margin. A crop of only the central boxes would lose all three handoffs. A collection entry should identify any partial crop and link it back to the full figure and caption.

## Two analyses share a baseline

Liu et al. investigate how food trade changes the distribution of scarce water use across basins and cities. Their methods compare observed trade with a no-trade counterfactual. They also construct a different counterfactual for each ordered pair of regions by introducing just that trade flow into the no-trade baseline. The signed change in the environmental Gini coefficient indicates the effect of that flow. The authors use the median absolute change across flows to standardize the effects. See Figure 3, Eqs. (7)–(9), and the intervention design on pp. 9–10. [Liu et al., PNAS](https://doi.org/10.1073/pnas.2610855123) · [Bibliographic record](https://pubmed.ncbi.nlm.nih.gov/42579491/)

| Branch | Input and comparison | Use in the figure |
| --- | --- | --- |
| Overall comparison | Observed trade and no trade | Summarize the change in the environmental Gini coefficient under the overall trade pattern. |
| Flow-specific effects | Each single-flow counterfactual and the same no-trade baseline | Populate a matrix of ordered region pairs. Use the sign of each flow's effect in consumption redirection. |
| Production reallocation | A region's share of available water and its share of water use | Identify regions for changes in the location of production. |

**Drawing decision.** Put the shared baseline between the two comparisons. Draw their outputs separately. A line from the overall coefficient change to the matrix would imply a decomposition that the study does not perform.

An image-model prompt for this *adapted* framework could read as follows.

> Draw a landscape diagram with a narrow problem band above three methods panels. Use basin boundaries and a trade link between cities to show the scale mismatch. In the first methods panel combine a city input–output matrix and basin water stress to show the scarce-water flows. In the second, place one no-trade baseline between an observed-trade comparison and a one-flow-at-a-time comparison. The first produces a coefficient comparison. The second produces a region-pair matrix. In the third panel, use the sign of the flow-specific effect for consumption redirection. Use regional water availability relative to use for production reallocation. Both feed the intervention scenarios. Draw symbolic cells without numerical values. Use only these visible labels — “Problem”, “Basin–City Scale Mismatch”, “Methods”, “Scarce-Water Flows”, “Observed Trade”, “No Trade”, “One Flow at a Time”, “Environmental Gini”, “Flow-Specific Effects”, “Water Availability and Use”, “Consumption Redirection”, “Production Reallocation” and “Intervention Scenarios”.

## The same material can support two figures

**Fictional excerpt.** Section 1 asks how changing procurement origins affects supply-chain emissions. Section 2 holds purchasing totals and emissions intensities fixed and compares a baseline procurement pattern with changed sourcing in the same input–output model. Section 3 reports lower national supply-chain emissions and higher emissions in some producing regions relative to baseline.

- **Research framework.** Put the procurement question above the two scenarios. Place the fixed totals and intensities where they apply to both, connect the scenarios to the same accounting model and stop at the comparison design. The evidence is in §§1–2.
- **Graphical abstract.** Compress the shared design into one small region. Show the national decrease and the increases in some producing regions, both relative to baseline. Section 3 supplies directions only, so use text or equal-sized directional symbols.
- **If only §§1–2 are supplied.** Deliver the planned comparison. A findings panel can be added when the results are available.

## An editable business process

The [example plan](../examples/approval-plan.json) includes the full fictional source in three short statements. It records three roles, four nodes and four connections. The complete-materials branch hands the application to the reviewer. The missing-materials branch sends a list back to the applicant, who supplies the missing items and resubmits. The source ends with review and registration.

For a plan-only request, deliver the nodes, branches, their conditions and the lane layout. For a Draw.io request, render the same plan, reopen the file and move the review node to check the connector. For a PowerPoint or Visio request, carry those same relationships into native objects in the chosen format. [Editable diagram](../examples/approval.drawio) · [PNG preview](../examples/approval.png)
