# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-JALSA.webp

Name: fm1-JALSA
Version: 0.9
Release: 1.beta%{?dist}
Summary: A pocket band for Khaleeji music, the music of the Arabian Gulf. Choose one of nine rhythms, press PLAY and join the drums, claps and bass on oud, qanun or six other instruments. Change any beat on the lit keys, record two loops, or let JALSA write you a song. In English and Arabic. Beta.
License: MPL-2.0
URL: https://github.com/budzah/jalsa
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/jalsa-0.9-beta.fwsc

%description
A pocket band for Khaleeji music, the music of the Arabian Gulf. Choose one of nine rhythms, press PLAY and join the drums, claps and bass on oud, qanun or six other instruments. Change any beat on the lit keys, record two loops, or let JALSA write you a song. In English and Arabic. Beta.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9-1.beta
- update to Wed Dec 30 2026-1