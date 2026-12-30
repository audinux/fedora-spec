# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ALEMAJER33.webp

Name: fm1-ALEMAJER33
Version: 0.7.1
Release: 1%{?dist}
Summary: Ten worlds. One infinite journey. A generative psychedelic instrument exploring deep bass, hypnotic drums, ancestral rhythms, alien voices and organic soundscapes. MORPH 2.0 connects ten unique worlds. PORTAL creates continuous sonic journeys. Global BPM, MATA, MELTDOWN and live performance…
License: GPL-3.0
URL: https://github.com/alemajer/ALEMAJER33
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/alemajer33-0.7.1.fwsc

%description
Ten worlds. One infinite journey. A generative psychedelic instrument exploring deep bass, hypnotic drums, ancestral rhythms, alien voices and organic soundscapes. MORPH 2.0 connects ten unique worlds. PORTAL creates continuous sonic journeys. Global BPM, MATA, MELTDOWN and live performance…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7.1-1
- update to Wed Dec 30 2026-1