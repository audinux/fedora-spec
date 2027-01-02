# Status: active
# Tag: Drum, Presets
# Type: Presets
# Category: Synthesizer, Sequencer

Name: drumrox-kits
Version: 8.0.0
Release: 7%{?dist}
Summary: A set of drumrox drum kits
License: GPL-3.0-or-later
URL: https://github.com/psemiletov/drum_sklad
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://github.com/psemiletov/drum_sklad/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz

%description
Drum kits for Drumrox LV2 drum machine

%package -n license-%{name}
Summary: License and documentation for %{name}
License: GPL-3.0-or-later

%description -n license-%{name}
License and documentation from for %{name}

%package -n %{name}-Lel-DR8
Summary: Lel-DR8 drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Lel-DR8
Lel-DR8 drumkit for %{name}

%package -n %{name}-Lel-PSR
Summary: Lel-PSR drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Lel-PSR
Lel-PSR drumkit for %{name}

%package -n %{name}-Rokton-UDS
Summary: Rokton-UDS drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Rokton-UDS
Rokton-UDS drumkit for %{name}

%package -n %{name}-Tamil
Summary: Tamil drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Tamil
Tamil drumkit for %{name}

%package -n %{name}-TamilMultiLayered
Summary: TamilMultiLayered drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-TamilMultiLayered
TamilMultiLayered drumkit for %{name}

%package -n %{name}-Wooden
Summary: Wooden drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Wooden
Wooden drumkit for %{name}

%package -n %{name}-Fricke_MFB512
Summary: Fricke MFB512 drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Fricke_MFB512
Fricke MFB512 drumkit for %{name}

%package -n %{name}-Technics_PCM_DP50
Summary: Technics PCM DP50 drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Technics_PCM_DP50
Technics PCM DP50 drumkit for %{name}

%package -n %{name}-SoundMaster_SR-88
Summary: SoundMaster SR-88 drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-SoundMaster_SR-88
SoundMaster SR-88 drumkit for %{name}

%package -n %{name}-Sixties_Rock
Summary: Sixties Rock drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}
Obsoletes: %{name}-Ludwig_Sixties <= 3.0.1

%description -n %{name}-Sixties_Rock
Sixties Rock drumkit for %{name}

%package -n %{name}-Sixties_Basic
Summary: Sixties Basic drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}
Obsoletes: %{name}-Ludwig_Basic <= 3.0.1

%description -n %{name}-Sixties_Basic
Sixties Basic drumkit for %{name}

%package -n %{name}-ELI_CompuRhythm_CR_7030
Summary: ELI CompuRhythm CR 7030 drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-ELI_CompuRhythm_CR_7030
ELI CompuRhythm CR 7030 drumkit for %{name}

%package -n %{name}-Cheetah_SpecDrum_Standard
Summary: Cheetah SpecDrum Standard drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Cheetah_SpecDrum_Standard
Cheetah SpecDrum Standard drumkit for %{name}

%package -n %{name}-Cheetah_SpecDrum_Latin
Summary: Cheetah SpecDrum Latin drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Cheetah_SpecDrum_Latin
Cheetah SpecDrum Latin drumkit for %{name}

%package -n %{name}-Cheetah_SpecDrum_Electro
Summary: Cheetah SpecDrum Electro drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Cheetah_SpecDrum_Electro
Cheetah SpecDrum Electro drumkit for %{name}

%package -n %{name}-Cheetah_SpecDrum_Afro
Summary: Cheetah SpecDrum Afro drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Cheetah_SpecDrum_Afro
Cheetah SpecDrum Afro drumkit for %{name}

%package -n %{name}-GEM_Drum15
Summary: GEM Drum15 drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-GEM_Drum15
GEM Drum15 drumkit for %{name}

%package -n %{name}-Jazzkit
Summary: Jazzkit drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}
Obsoletes: %{name}-Gretch_Jazzkit <= 3.0.1

%description -n %{name}-Jazzkit
Jazzkit drumkit for %{name}

%package -n %{name}-MTI_AO_1
Summary: MTI AO-1 drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-MTI_AO_1
MTI AO-1 drumkit for %{name}

%package -n %{name}-ARP_Axxe
Summary: The ARP Axxe drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-ARP_Axxe
The ARP Axxe drumkit for %{name}

%package -n %{name}-Drumulator
Summary: The Drumulator drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Drumulator
The Drumulator drumkit for %{name}

%package -n %{name}-WatfordRhythmGenerator
Summary: The Watford Rhythm Generator drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-WatfordRhythmGenerator
The Watford Rhythm Generator drumkit for %{name}

%package -n %{name}-ChoosyHouseKit
Summary: The Choosy House Kit drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-ChoosyHouseKit
The Choosy House Kit drumkit for %{name}

%package -n %{name}-ElgamCarousel
Summary: The Elgam Carousel drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-ElgamCarousel
The Elgam Carousel drumkit for %{name}

%package -n %{name}-ASR-XPro
Summary: The ASR-X Pro drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-ASR-XPro
The ASR-X Pro drumkit for %{name}

%package -n %{name}-FormantaPolivoks
Summary: The Formanta Polivoks Kit drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-FormantaPolivoks
The Formanta Polivoks Kit drumkit for %{name}

%package -n %{name}-KloneDualPercussionSynthesiser
Summary: The Klone Dual Percussion Synthesiser Kit drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-KloneDualPercussionSynthesiser
The Klone Dual Percussion Synthesiser drumkit for %{name}

%package -n %{name}-Avangard
Summary: The Avangard drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Avangard
The Avangard drumkit for %{name}

%package -n %{name}-Sopromat
Summary: The Sopromat drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Sopromat
The Sopromat drumkit for %{name}

%package -n %{name}-Diskach
Summary: The Diskach drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Diskach
The Diskach drumkit for %{name}

%package -n %{name}-GoldenFarthing
Summary: The Golden Farthing drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-GoldenFarthing
The Golden Farthing drumkit for %{name}

%package -n %{name}-OMKit
Summary: The OM Kit drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-OMKit
The OM Kit drumkit for %{name}

%package -n %{name}-RITM
Summary: The RITM drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-RITM
The RITM drumkit for %{name}

%package -n %{name}-Tabla
Summary: The Tabla drumkit for %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n %{name}-Tabla
The Tabla drumkit for %{name}

%prep
%autosetup -n drum_sklad-%{version}

%install

install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/ARP_Axxe/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/ASR-XPro/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Avangard/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Cheetah_SpecDrum_Afro/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Cheetah_SpecDrum_Electro/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Cheetah_SpecDrum_Latin/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Cheetah_SpecDrum_Standard/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/ChoosyHouseKit/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Diskach/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Drumulator/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/ELI_CompuRhythm_CR_7030/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/ElgamCarousel/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/FormantaPolivoks/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Fricke_MFB512/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/GEM_Drum15/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/GoldenFarthing
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Jazzkit/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/KloneDualPercussionSynthesiser/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Lel-DR8/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Lel-PSR/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/MTI_AO_1/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/OMKit/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/RITM/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Rokton-UDS/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Sixties_Basic/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Sixties_Rock/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Sopromat/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/SoundMaster_SR-88/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Tamil/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/TamilMultiLayered/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Technics_PCM_DP50/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/WatfordRhythmGenerator/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Wooden/
install -m 755 -d %{buildroot}/%{_datadir}/drumrox-kits/Tabla/

cp -ra Cheetah\ SpecDrum\ Standard/* %{buildroot}/%{_datadir}/drumrox-kits/Cheetah_SpecDrum_Standard/
cp -ra Cheetah\ SpecDrum\ Latin/* %{buildroot}/%{_datadir}/drumrox-kits/Cheetah_SpecDrum_Latin/
cp -ra Cheetah\ SpecDrum\ Electro/* %{buildroot}/%{_datadir}/drumrox-kits/Cheetah_SpecDrum_Electro/
cp -ra Cheetah\ SpecDrum\ Afro/* %{buildroot}/%{_datadir}/drumrox-kits/Cheetah_SpecDrum_Afro/
cp -ra ELI\ CompuRhythm\ CR\ 7030/* %{buildroot}/%{_datadir}/drumrox-kits/ELI_CompuRhythm_CR_7030/
cp -ra Fricke\ MFB512/* %{buildroot}/%{_datadir}/drumrox-kits/Fricke_MFB512/
cp -ra GEM\ Drum15/* %{buildroot}/%{_datadir}/drumrox-kits/GEM_Drum15/
cp -ra Jazzkit/* %{buildroot}/%{_datadir}/drumrox-kits/Jazzkit/
cp -ra Lel-DR8/* %{buildroot}/%{_datadir}/drumrox-kits/Lel-DR8/
cp -ra Lel-PSR/* %{buildroot}/%{_datadir}/drumrox-kits/Lel-PSR/
cp -ra Sixties\ Rock/* %{buildroot}/%{_datadir}/drumrox-kits/Sixties_Rock/
cp -ra Sixties\ Basic/* %{buildroot}/%{_datadir}/drumrox-kits/Sixties_Basic/
cp -ra MTI\ AO-1/* %{buildroot}/%{_datadir}/drumrox-kits/MTI_AO_1/
cp -ra Rokton\ UDS/* %{buildroot}/%{_datadir}/drumrox-kits/Rokton-UDS/
cp -ra SoundMaster\ SR-88/* %{buildroot}/%{_datadir}/drumrox-kits/SoundMaster_SR-88/
cp -ra Tamil/* %{buildroot}/%{_datadir}/drumrox-kits/Tamil/
cp -ra TamilMultiLayered/* %{buildroot}/%{_datadir}/drumrox-kits/TamilMultiLayered/
cp -ra Technics\ PCM\ DP50/* %{buildroot}/%{_datadir}/drumrox-kits/Technics_PCM_DP50/
cp -ra Wooden/* %{buildroot}/%{_datadir}/drumrox-kits/Wooden/
cp -ra ARP\ Axxe/* %{buildroot}/%{_datadir}/drumrox-kits/ARP_Axxe/
cp -ra Drumulator/* %{buildroot}/%{_datadir}/drumrox-kits/Drumulator/
cp -ra Watford\ Rhythm\ Generator/* %{buildroot}/%{_datadir}/drumrox-kits/WatfordRhythmGenerator/
cp -ra Choosy\ House\ Kit/* %{buildroot}/%{_datadir}/drumrox-kits/ChoosyHouseKit/
cp -ra Elgam\ Carousel/*  %{buildroot}/%{_datadir}/drumrox-kits/ElgamCarousel/
cp -ra ASR-X\ Pro/* %{buildroot}/%{_datadir}/drumrox-kits/ASR-XPro/
cp -ra Formanta\ Polivoks/* %{buildroot}/%{_datadir}/drumrox-kits/FormantaPolivoks/
cp -ra Klone\ Dual\ Percussion\ Synthesiser/* %{buildroot}/%{_datadir}/drumrox-kits/KloneDualPercussionSynthesiser/
cp -ra Avangard/* %{buildroot}/%{_datadir}/drumrox-kits/Avangard/
cp -ra Sopromat/* %{buildroot}/%{_datadir}/drumrox-kits/Sopromat/
cp -ra Diskach/* %{buildroot}/%{_datadir}/drumrox-kits/Diskach/
cp -ra Golden\ Farthing/* %{buildroot}/%{_datadir}/drumrox-kits/GoldenFarthing/
cp -ra OM\ Kit/* %{buildroot}/%{_datadir}/drumrox-kits/OMKit/
cp -ra RITM/* %{buildroot}/%{_datadir}/drumrox-kits/RITM/
cp -ra Tabla/* %{buildroot}/%{_datadir}/drumrox-kits/Tabla/

%files -n license-%{name}
%doc README.md
%license LICENSE

%files -n %{name}-Lel-DR8
%{_datadir}/drumrox-kits/Lel-DR8/*

%files -n %{name}-Lel-PSR
%{_datadir}/drumrox-kits/Lel-PSR/*

%files -n %{name}-Rokton-UDS
%{_datadir}/drumrox-kits/Rokton-UDS/*

%files -n %{name}-Tamil
%{_datadir}/drumrox-kits/Tamil/*

%files -n %{name}-TamilMultiLayered
%{_datadir}/drumrox-kits/TamilMultiLayered/*

%files -n %{name}-Wooden
%{_datadir}/drumrox-kits/Wooden/*

%files -n %{name}-Fricke_MFB512
%{_datadir}/drumrox-kits/Fricke_MFB512/*

%files -n %{name}-Technics_PCM_DP50
%{_datadir}/drumrox-kits/Technics_PCM_DP50/*

%files -n %{name}-SoundMaster_SR-88
%{_datadir}/drumrox-kits/SoundMaster_SR-88/*

%files -n %{name}-Sixties_Rock
%{_datadir}/drumrox-kits/Sixties_Rock/*

%files -n %{name}-Sixties_Basic
%{_datadir}/drumrox-kits/Sixties_Basic/*

%files -n %{name}-ELI_CompuRhythm_CR_7030
%{_datadir}/drumrox-kits/ELI_CompuRhythm_CR_7030/*

%files -n %{name}-Cheetah_SpecDrum_Standard
%{_datadir}/drumrox-kits/Cheetah_SpecDrum_Standard/*

%files -n %{name}-Cheetah_SpecDrum_Latin
%{_datadir}/drumrox-kits/Cheetah_SpecDrum_Latin/*

%files -n %{name}-Cheetah_SpecDrum_Electro
%{_datadir}/drumrox-kits/Cheetah_SpecDrum_Electro/*

%files -n %{name}-Cheetah_SpecDrum_Afro
%{_datadir}/drumrox-kits/Cheetah_SpecDrum_Afro/*

%files -n %{name}-GEM_Drum15
%{_datadir}/drumrox-kits/GEM_Drum15/*

%files -n %{name}-Jazzkit
%{_datadir}/drumrox-kits/Jazzkit/*

%files -n %{name}-MTI_AO_1
%{_datadir}/drumrox-kits/MTI_AO_1/*

%files -n %{name}-ARP_Axxe
%{_datadir}/drumrox-kits/ARP_Axxe/*

%files -n %{name}-Drumulator
%{_datadir}/drumrox-kits/Drumulator/*

%files -n %{name}-WatfordRhythmGenerator
%{_datadir}/drumrox-kits/WatfordRhythmGenerator/*

%files -n %{name}-ChoosyHouseKit
%{_datadir}/drumrox-kits/ChoosyHouseKit/*

%files -n %{name}-ElgamCarousel
%{_datadir}/drumrox-kits/ElgamCarousel/*

%files -n %{name}-ASR-XPro
%{_datadir}/drumrox-kits/ASR-XPro/*

%files -n %{name}-FormantaPolivoks
%{_datadir}/drumrox-kits/FormantaPolivoks/*

%files -n %{name}-KloneDualPercussionSynthesiser
%{_datadir}/drumrox-kits/KloneDualPercussionSynthesiser/*

%files -n %{name}-Avangard
%{_datadir}/drumrox-kits/Avangard/*

%files -n %{name}-Sopromat
%{_datadir}/drumrox-kits/Sopromat/*

%files -n %{name}-Diskach
%{_datadir}/drumrox-kits/Diskach/*

%files -n %{name}-GoldenFarthing
%{_datadir}/drumrox-kits/GoldenFarthing/*

%files -n %{name}-OMKit
%{_datadir}/drumrox-kits/OMKit/*

%files -n %{name}-RITM
%{_datadir}/drumrox-kits/RITM/*

%files -n %{name}-Tabla
%{_datadir}/drumrox-kits/Tabla/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 8.0.0-7
- update to 8.0.0-7

* Mon Nov 30 2026 Yann Collette <ycollette.nospam@free.fr> - 7.0.1-7
- update to 7.0.1-7

* Sun Nov 15 2026 Yann Collette <ycollette.nospam@free.fr> - 7.0.0-7
- update to 7.0.0-7

* Thu Oct 08 2026 Yann Collette <ycollette.nospam@free.fr> - 6.0.0-7
- update to 6.0.0-7

* Tue May 05 2026 Yann Collette <ycollette.nospam@free.fr> - 5.0.0-7
- update to 5.0.0-7

* Thu Dec 18 2025 Yann Collette <ycollette.nospam@free.fr> - 4.0.0-7
- update to 4.0.0-7

* Sat Aug 30 2025 Yann Collette <ycollette.nospam@free.fr> - 3.0.1-7
- update to 3.0.1-7

* Thu May 22 2025 Yann Collette <ycollette.nospam@free.fr> - 3.0.0-7
- update to 3.0.0-7

* Sun Apr 20 2025 Yann Collette <ycollette.nospam@free.fr> - 2.0.1-6
- update to 2.0.1-6

* Sun Mar 30 2025 Yann Collette <ycollette.nospam@free.fr> - 2.0.0-6
- update to 2.0.0-6

* Thu Sep 12 2024 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-6
- update to 135e0dde0c81e62567654a2557eee35b2bb59016

* Sat Aug 17 2024 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-5
- update to 135e0dde0c81e62567654a2557eee35b2bb59016 - drumkit fix

* Tue Aug 13 2024 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-4
- update to 0.0.1-4

* Tue Aug 06 2024 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-3
- update to 0.0.1-3

* Tue Apr 09 2024 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-2
- update to 0.0.1-2

* Sun Jul 02 2023 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-1
- Initial build
