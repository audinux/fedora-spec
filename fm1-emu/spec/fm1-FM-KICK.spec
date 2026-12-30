# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM-KICK.webp

Name: fm1-FM-KICK
Version: 0.5.1
Release: 1%{?dist}
Summary: A kick drum synthesizer with a sequencer of up to 32 steps: seven kinds of kick and 48 parameters, p-locks of any parameter on any step, step conditions and chance, nine generators, four LFOs, live and final effects with a hall reverb, three pattern banks, four projects and six themes.
License: MPL-2.0
URL: https://github.com/davidamomusic/fm-kick
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fmkick-0.5.1.fwsc

%description
A kick drum synthesizer with a sequencer of up to 32 steps: seven kinds of kick and 48 parameters, p-locks of any parameter on any step, step conditions and chance, nine generators, four LFOs, live and final effects with a hall reverb, three pattern banks, four projects and six themes.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.1-1
- update to Wed Dec 30 2026-1