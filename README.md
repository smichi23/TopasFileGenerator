## TopasFileGenerator

This library aims to provide templates to enable users to automatically generate input files for Monte Carlo TOPAS code.
This also include generators that reproduces LDR brachytherapy treatment plans based on patient anatomy.

A similar library has been developed for the egs_brachy Monte Carlo code (see https://gitlab.chudequebec.ca/sam23/egs_brachy_file_generator for more details).

## License

The TopasFileGenerator code is copyrighted Samuel Ouellet and Francisco Berumen. TopasFileGenerator is distributed as free software according to the terms
of the GNU Affero General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option), any later
version (http://www.gnu.org/licenses/).

## Documentation
*Please note that the following documentation was automatically translated from french
text using DeepL. It may contain some errors.

This library is the equivalent of the egs_brachy_file_generator library, but this time for TOPAS. The various template
sections associated with the basic elements of a Monte Carlo simulation are grouped together, with all the sources in
the HDR_brachy and LDR_brachy folders. In the case of the TopasFileGenerator library, all source definitions validated
by Berumen et al and Poher et al are included. In the case of scorers and geometry types, the templates are present 
in folders of the same name. Finally, the choice of physics and all optional TOPAS functionalities are grouped together
in the general_parameters_commands folder. The module generate_topas_input_from_dicom_extractor contains the two methods for producing
TG43 simulations and the one based on patient anatomy. A special feature of TOPAS is that the dose grid can be adjusted
to any dimension, as well as offering the possibility of reproducing the resolution of the CT or clinical dose grid. 
For TG43-style simulations, the temporal functionality of TOPAS is used with equal time weightings for each source,
thus enabling the source independence of TG43 to be reproduced. Sources are always assumed to be aligned with the z
axis of the patient coordinate system. This approximation has been shown to produce differences of less than 1% in
dosimetric indices for the prostate and urethra, when compared with those obtained by considering the actual orientation.

Additionally, the user has the option of producing DICOM SR reports using the 
Dicom SR Builder Python library (see https://gitlab.chudequebec.ca/sam23/dicom-sr-builder for more details). The produced SR contains the simulation parameters used, such
as the Monte Carlo code version, the tracklength estimator used, the source model according to egs_brachy nomenclature
and the set of organs used, including their density and volume when their density comes from CT values. When using the
recalculation pipeline, these sequences are joined to the logs of the complete pipeline, following the logical structure
illustrated in the following figure:

![alt text](./sr_structure.png?raw=true)

### Usage

For examples, see the examples folder.

## Installation

To install this package, one can simply use the following command:

```bash
pip install git+https://gitlab.chudequebec.ca/sam23/topasfilegenerator.git
```
Please note that this package was developped using Python 3.8. It is not guaranteed to work with other versions of Python.


## Contact

For more information about TopasFileGenerator please contact:

- Samuel Ouellet <samuel.ouellet.10@ulaval.ca>
- Francisco Berumen <francisco.berumen-murillo.1@ulaval.ca>
- Luc Beaulieu <luc.beaulieu@phy.ulaval.ca>

## Citing TopasFileGenerator

Citations of TopasFileGenerator use the following references:

- Ouellet, S. et al. A Monte Carlo dose recalculation pipeline for durable datasets: an I-125 LDR prostate brachytherapy use case.   Physics in Medicine & Biology 68, 235001 (2023).
- Francisco Berumen, Yunzhi Ma, José Ramos-Méndez, Joseph Perl, and Luc Beaulieu. “Validation of the TOPAS Monte Carlo toolkit for HDR brachytherapy simulations”, Brachytherapy (2021) https://doi.org/10.1016/j.brachy.2020.12.007
- Poher A, Berumen F, Ma Y, Perl J and Beaulieu L 2023 Validation of the TOPAS Monte Carlo toolkit for LDR brachytherapy simulations
Phys Med 107 (Elsevier) 102516

## Reporting Bugs

Please report any issues you find using the [issue
tracker on GitLab](https://gitlab.chudequebec.ca/sam23/topasfilegenerator/-/issues)

## Contributing to TopasFileGenerator

Bug fixes and additional features are welcomed via pull requests on
Gitlab.

## Commit history (change log)

The complete commit history (i.e., change log) can be consulted https://gitlab.chudequebec.ca/sam23/topasfilegenerator/-/commits/master.
