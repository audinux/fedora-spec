# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Del_Rio.webp

Name: fm1-Del_Rio
Version: 1.0.3
Release: 1%{?dist}
Summary: A rhythm box of ceremony percussion: djembe, cajon, udu, clapsticks, maracas and triangle on the black keys, a step sequencer on the white keys. The berimbau and the capoeira's bateria have their own page. A tanpura and a shruti box sound alone or under the rhythm.
License: MPL-2.0
URL: https://github.com/jsopdebeeck/fm1-delrio
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/delrio-1.0.3.fwsc

%description
A rhythm box of ceremony percussion: djembe, cajon, udu, clapsticks, maracas and triangle on the black keys, a step sequencer on the white keys. The berimbau and the capoeira's bateria have their own page. A tanpura and a shruti box sound alone or under the rhythm.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.3-1
- update to Wed Dec 30 2026-1