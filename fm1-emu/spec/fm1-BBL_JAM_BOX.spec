# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BBL_JAM_BOX.webp

Name: fm1-BBL_JAM_BOX
Version: 1.0.1
Release: 1%{?dist}
Summary: A 6-track groovebox for jamming, in the style of Digitone and Model:Cycles: FM drums and synth, 808 drums, a mono synth and a sampler, with p-locks, slides, LFOs and live recording.
License: GPL-3.0
URL: https://github.com/UnkleBlairy/BBL-JAM-BOX
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bbljambox-1.0.1.fwsc

%description
A 6-track groovebox for jamming, in the style of Digitone and Model:Cycles: FM drums and synth, 808 drums, a mono synth and a sampler, with p-locks, slides, LFOs and live recording.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Wed Dec 30 2026-1