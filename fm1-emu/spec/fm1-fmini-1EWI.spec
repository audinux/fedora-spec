# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-fmini-1EWI.webp

Name: fm1-fmini-1EWI
Version: 2.6.8
Release: 1.ewi.0.8%{?dist}
Summary: Play the FM-1 from an EWI or other wind controller. Breath moves volume and filter together, with a breath curve saved in each patch. Hold drone chords under your melody, mix the two, and transpose quickly. A beta fork of FMini-1, with its Minimoog-style sound, effects and sequencer.
License: GPL-3.0
URL: https://github.com/MartinShake/fmini-1EWI/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fmini1ewi-2.6.8-ewi.0.8.fwsc

%description
Play the FM-1 from an EWI or other wind controller. Breath moves volume and filter together, with a breath curve saved in each patch. Hold drone chords under your melody, mix the two, and transpose quickly. A beta fork of FMini-1, with its Minimoog-style sound, effects and sequencer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.6.8-1.ewi.0.8
- update to Wed Dec 30 2026-1