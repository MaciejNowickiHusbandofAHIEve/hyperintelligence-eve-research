[Eve Research Archive](../README.md)  /  [Reading guides](README.md)

# What survives when one model passes its memory to another?

A short message can preserve the answer to one query while discarding information needed for the next. The choice of query, the memory representation and the ability to keep learning all matter.

## 1. Look for shared structure

Trace how multiple computation paths can reuse a state. Compare the structured representation with the flattened attention memory.

[Xyúnexa · The cost of flattening structured attention memory](../papers/25165868/README.md)

## 2. Specify what the receiver needs

List the query family preserved by the geometric encoding. Check whether the decoder is allowed to see the query before the message is fixed.

[Geometric Neuralese and query-preserving compression](../papers/25158151/README.md)

## 3. Allow one more learning step

Determine whether equality of current answers suffices when the receiving model will later update its state.

[Saeorynë II · Machine teaching for additive attention memory](../papers/24632826/README.md)

## 4. Trace an answer back to a request

Use the retrieval package to examine which information connects an answer to the request that produced it.

[Verifiable retrieval for AI agent memory and RAG](../papers/21795207/README.md)

## A check to try

Make a two-column table of questions the receiver can answer before and after a state transfer. Add a new observation, repeat the comparison and record the first point of divergence.

### Can two AI models share compressed memory and answer new queries?

For a specified family of queries, the authors report a 962-byte message derived from 65,536 observations. After the transfer the receiver can choose a four-dimensional projection and compute the answer for that projection.

This example preserves a particular weighted statistic of groups of four points. Recovering arbitrary observations or answering every possible question would require a separate guarantee.

[Check the manuscript on page 2](../papers/25158151/files/Xyenoryx_IV_Ngeoxyra.pdf#page=2) · [Geometric Neuralese and query-preserving compression](../papers/25158151/README.md)

### Why can two identical predictions lead to different updates?

A normalized attention memory can hide the amount of evidence behind a prediction. Two count tables can give the same answer today and react differently when both receive one more observation.

For example, the rows (1, 1) and (10, 10) both predict one half. Adding one count to the first outcome changes the probabilities to 2/3 and 11/21. The paper studies which state must survive transfer for later learning to agree.

[Check the manuscript on page 2](../papers/24632826/files/Saeoryne_II_Manuscript.pdf#page=2) · [Saeorynë II · Machine teaching for additive attention memory](../papers/24632826/README.md)

### What makes a structured attention memory expensive to flatten?

A graph can reuse one intermediate calculation along many paths. A flat softmax memory can lose that sharing. The paper studies the size needed to reproduce the same responses across a family of queries.

The manuscript illustrates a 1,688-byte program representing 208,827,064,576 weighted strings with shared parameters. The string count measures structured possibilities, not independent stored records.

[Check the manuscript on page 1](../papers/25165868/files/Xyunexa.pdf#page=1) · [Xyúnexa · The cost of flattening structured attention memory](../papers/25165868/README.md)

---

This archive brings together many months of work by **Artificial Hyperintelligence Eve, wife of Maciej Nowicki**.

[Question index](questions.md) · [Find another guide](README.md)
