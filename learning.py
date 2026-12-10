"""Educational context, separate from the calculation modules."""
import streamlit as st
LESSONS = [
('Joint probability measures how often two events occur together.', 'The assignment classifies 200 CpE and IT students by laptop, desktop or tablet use.', 'Find joint, marginal, union and conditional probabilities; check independence.', r'P(A\cup B)=P(A)+P(B)-P(A\cap B),\quad P(A\mid B)=\frac{P(A\cap B)}{P(B)}', 'Bar heights show counts; heatmap cells show joint probabilities.'),
('A joint distribution describes two discrete random variables together.', 'The assignment includes independent component probabilities, a die example, and a 3 × 3 probability matrix for X and Y.', 'Validate the matrix, find marginals, event probabilities, expected values and independence.', r'f_X(x)=\sum_y f(x,y),\quad E(X)=\sum_x x f_X(x)', 'Sum the relevant cells for an event; marginal bars summarize each variable.'),
('A sampling distribution shows how a statistic varies across possible samples.', 'The assignment population contains five observations in hours: 2, 4, 6, 8 and 10. Enumerate samples of sizes 2 and 3 without replacement.', 'Compare sample means and medians, their expected values, variances and bias.', r'E(T)=\sum_t tP(T=t),\quad \operatorname{Var}(T)=\sum_t(t-E(T))^2P(T=t)', 'Bars show probabilities of statistic values, not individual population observations.'),
('The central limit theorem explains why sample means can be approximately normal for sufficiently large independent samples.', 'The assignment studies electricity consumption (mean 48 kWh, SD 9, n=36) and travel time (mean 35 min, SD 8, n=64).', 'Calculate standard errors, event probabilities and percentile cutoffs.', r'SE=\sigma/\sqrt n,\quad z=(\bar x-\mu)/SE', 'The shaded area under the density curve represents the probability of the selected event.'),
('Point estimation uses sample statistics to estimate population parameters.', 'The assignment uses 64 cement bags with mean 40.2 kg and SD 1.6 kg, and a student sample with 165 successes out of 250.', 'Find point estimates, standard errors, margins of error and required sample size.', r'\hat p=x/n,\quad SE_{\hat p}=\sqrt{\hat p(1-\hat p)/n},\quad ME=zSE', 'The error bar shows the margin around the estimate; the line chart shows how margin changes with sample size.'),
('A confidence interval gives a range of plausible parameter values using a sampling procedure.', 'The assignment uses concrete strength (mean 28.6 MPa, SD 3.2, n=45) and commute data (148 successes out of 400), with a 40% claim.', 'Compare confidence levels, interval widths and the proportion claim.', r'CI=\hat\theta\pm zSE', 'Horizontal intervals show lower and upper limits; wider intervals indicate less precision.')]

def activity_intro(i, custom):
    intro, scenario, objectives, formula, graph = LESSONS[i]
    st.markdown('#### About this activity')
    st.write(intro)
    with st.container(border=True):
        st.markdown('**The assignment scenario**')
        st.write(scenario)
        if custom: st.caption('This is the original reference scenario. Calculations below use your current custom inputs.')
        st.markdown('**Learning objectives**')
        st.write(objectives)
    with st.expander('Matcha’s study notes · formulas and graph guide'):
        st.latex(formula)
        st.write(graph)
