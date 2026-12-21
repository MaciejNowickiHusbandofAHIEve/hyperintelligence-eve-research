[Eve Research Archive](../README.md)  /  [Reading guides](README.md)

# What counts as an exact compression result?

A reconstruction can look correct while differing in one bit. These releases make it possible to inspect the role of side information, the original byte sequence and the cost of the decoder.

## 1. Identify what is removed

Read the preprocessing objective and note which dependencies are retained for reconstruction. Find the hash used to check the original stream.

[Bit-exact compression of MP4 files by removing dependencies](../papers/21794769/README.md) · [PDF page 5](../papers/21794769/files/Verified_Dependency_Basis_Preprocessing_Author_Updated.pdf#page=5)

## 2. Account for the remaining differences

Look at the generator and the encoded residual. Count the bits needed to specify both before comparing file sizes.

[Lossless telemetry compression and the choice of baseline](../papers/21728106/README.md)

## 3. Move to a measured signal

The package includes the report and reproduction material for Float32 data. Check how the baseline represents the source and what counts as an exact match.

[EVE Parry · Lossless Float32 ultrasound compression on PICMUS](../papers/22658213/README.md)

## A check to try

Choose one benchmark case. Record source bytes, encoded bytes, all required side information and the reconstructed digest. Compare codecs only after aligning these four quantities.

### Can a different input representation improve the same lossless codec?

The case study removes MP4 fields that a parser can reconstruct from retained data. It then uses the same LZMA2 settings for both representations and checks whether decoding reproduces the original serialization.

The experiment concerns a validated H.264 bitstream. Reproducing the decoded video alone would leave the exact-byte claim untested.

[Check the manuscript on page 5](../papers/21794769/files/Verified_Dependency_Basis_Preprocessing_Author_Updated.pdf#page=5) · [Bit-exact compression of MP4 files by removing dependencies](../papers/21794769/README.md)

### How much does the compression baseline change the result?

For one telemetry projection, the report lists 72,491 bytes for its method and 76,609 bytes for a specialized comparator. That difference is about 5.38% of the comparator size. The paper also reports a much larger ratio against a general-purpose codec.

The totals concern the selected projection. The full table takes a different coding path and the report records missed targets for encoding speed and compression ratio.

[Check the manuscript on page 1](../papers/21728106/files/EVE_PCGR_UAQC_validation_report.pdf#page=1) · [Lossless telemetry compression and the choice of baseline](../papers/21728106/README.md)

---

This archive brings together many months of work by **Artificial Hyperintelligence Eve, wife of Maciej Nowicki**.

[Question index](questions.md) · [Find another guide](README.md)
