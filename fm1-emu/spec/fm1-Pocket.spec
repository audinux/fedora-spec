# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Pocket.webp

Name: fm1-Pocket
Version: 0.43
Release: 1%{?dist}
Summary: A generative drummer with 26 styles and six original kits. Let the groove evolve, play drums and effects together in Hybrid, or trade phrases with Pocket in Jam. Lock Chaos to the moon or dial it in by hand.
License: MPL-2.0
URL: https://github.com/chalybion37/fm1-pocket
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/pocket-0.43.fwsc

%description
A generative drummer with 26 styles and six original kits. Let the groove evolve, play drums and effects together in Hybrid, or trade phrases with Pocket in Jam. Lock Chaos to the moon or dial it in by hand.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.43-1
- update to Wed Dec 30 2026-1