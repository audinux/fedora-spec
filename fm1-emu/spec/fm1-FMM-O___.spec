# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-FMM-O___
Version: 0.1.8
Release: 1%{?dist}
Summary: Drone/doom instrument for the FM-1: a sustained chord stack on the left keys and a sustaining solo on the right, sampled attacks, real cabinet IRs, and generative drift that evolves held chords for minutes.
License: MPL-2.0
URL: https://github.com/Tower0fSilence/FMM-O-
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fmmo-0.1.8.fwsc

%description
Drone/doom instrument for the FM-1: a sustained chord stack on the left keys and a sustaining solo on the right, sampled attacks, real cabinet IRs, and generative drift that evolves held chords for minutes.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.8-1
- update to Mon Dec 14 2026-1