# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-Manta.webp

Name: fm1-Manta
Version: 1.1
Release: 1%{?dist}
Summary: Generative Latin grooves for the FM-1: a band on the clave in twelve styles, from salsa and mambo to bolero, bossa and tango, with sampled percussion, upright piano, brass, sax, violins and double bass. Lead the band with hits and a mambo, take the trumpet solo on the keys, or play and edit each…
License: GPL-3.0
URL: https://github.com/delirioux/manta
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/manta-1.1.fwsc

%description
Generative Latin grooves for the FM-1: a band on the clave in twelve styles, from salsa and mambo to bolero, bossa and tango, with sampled percussion, upright piano, brass, sax, violins and double bass. Lead the band with hits and a mambo, take the trumpet solo on the keys, or play and edit each…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Thu Dec 17 2026-1