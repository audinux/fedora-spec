# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SAMSARA.webp

Name: fm1-SAMSARA
Version: 1.0.0
Release: 1%{?dist}
Summary: A slow generative ambient piece that plays itself for hours and never repeats: a choir pad, soft bells, a gliding bass and a rare low ground drift through harmonies and colours like weather. Four pieces, four knobs to tend it (Mood, Density, Drift, Space). A fork of AMB-1.
License: MPL-2.0
URL: https://github.com/tomorrowsman/fm1-samsara
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/samsara-1.0.0.fwsc

%description
A slow generative ambient piece that plays itself for hours and never repeats: a choir pad, soft bells, a gliding bass and a rare low ground drift through harmonies and colours like weather. Four pieces, four knobs to tend it (Mood, Density, Drift, Space). A fork of AMB-1.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Wed Dec 30 2026-1