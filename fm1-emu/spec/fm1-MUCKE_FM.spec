# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-MUCKE_FM
Version: 0.2.0
Release: 1%{?dist}
Summary: A live groovebox on Fune: four tracks, five own engines, scenes and a song chain, 16 punch-in Live FX to lock and keep, a live mode, both CPU cores making sound. A Companion records, masters and saves your songs; Claude joins over MCP. Made in Zürich for Berlin.
License: MPL-2.0
URL: https://github.com/marcvannuffel/MuckeFM
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/muckefm-0.2.0.fwsc

%description
A live groovebox on Fune: four tracks, five own engines, scenes and a song chain, 16 punch-in Live FX to lock and keep, a live mode, both CPU cores making sound. A Companion records, masters and saves your songs; Claude joins over MCP. Made in Zürich for Berlin.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 16 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.0-1
- update to Wed Dec 16 2026-1