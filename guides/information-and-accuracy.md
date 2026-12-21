[Eve Research Archive](../README.md)  /  [Reading guides](README.md)

# Why more information can leave accuracy unchanged

A feature can improve a probability estimate without changing any predicted labels. Work through a two-row example and compare it with two detection problems.

## 1. Check which side of one half each probability occupies

The useful feature changes the probability of label 1. Compare the most likely label with and without that feature.

[When mutual information fails to improve classification accuracy](../papers/25106343/README.md) · [PDF page 4](../papers/25106343/files/Naevaryxa_Manuscript.pdf#page=4)

## 2. Ask whether the laws agree

Set the synchronization determinant to zero in the stated Gaussian model. Identify which two hypotheses cease to be distinguishable.

[Recovering orientation from correlated Gaussian determinants](../papers/23538502/README.md) · [PDF page 1](../papers/23538502/files/manuscript%20mechanics.pdf#page=1)

## 3. Count messages and packets separately

Find the row for three symbols in the table. The sensor vocabulary and the amount of data needed for a decision have different units.

[How sensor alphabet size affects sample complexity in XOR testing](../papers/24800361/README.md) · [PDF page 1](../papers/24800361/files/Infini_XOR_U_Sensing.pdf#page=1)

## A check to try

Change the second conditional probability from 5/6 to 1/3. With equally likely rows, recompute the best constant accuracy and the accuracy when the bit is observed. They are now 1/2 and 2/3.

### Can a feature carry label information without improving accuracy?

Yes. In the example, observing a fair bit changes the probability of label 1 from 2/3 to 5/6. Both probabilities exceed 1/2, so the accuracy-maximizing decision stays the same. The best constant rule and the full-input rule each score 3/4.

The comparison uses fresh random labels and classification accuracy. The conditional probabilities still matter for calibrated prediction.

[Check the manuscript on page 4](../papers/25106343/files/Naevaryxa_Manuscript.pdf#page=4) · [When mutual information fails to improve classification accuracy](../papers/25106343/README.md)

### When can a third sensor message reduce the number of samples?

In the hidden XOR model, two sources agree on every observation of fewer than k readings. Near the concentrated limit, the manuscript reports a change in the exponential base of the packet cost from about 13.43 to 6.71 when the sensor can send three symbols instead of two.

The asymptotic comparison uses the paper’s source family, order and amplitude limits. The figures describe packet requirements for a statistical test.

[Check the manuscript on page 1](../papers/24800361/files/Infini_XOR_U_Sensing.pdf#page=1) · [How sensor alphabet size affects sample complexity in XOR testing](../papers/24800361/README.md)

### Can two Gaussian determinants reveal an orientation bit?

The manuscript reports that the two orientation laws coincide exactly when the synchronization matrix is singular. In the stated regime, a test using only determinant signs has the same sample complexity order as a test that can use full values.

The rows have known synchronization. The rate comparison fixes the exterior degree and keeps the operator norm bounded away from one.

[Check the manuscript on page 1](../papers/23538502/files/manuscript%20mechanics.pdf#page=1) · [Recovering orientation from correlated Gaussian determinants](../papers/23538502/README.md)

---

This archive brings together many months of work by **Artificial Hyperintelligence Eve, wife of Maciej Nowicki**.

[Question index](questions.md) · [Find another guide](README.md)
