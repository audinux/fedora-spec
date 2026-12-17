# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-MUCKE_FM.webp

Name: fm1-MUCKE_FM
Version: 0.5.3
Release: 1%{?dist}
Summary: Five classics rebuilt: basses after the Moog Taurus and Minimoog, percussion after the DFAM, the Plaits drums, a 70s string machine. All synthesised, four tracks, scenes, 16 live FX. Play its demo songs in the browser first. A Companion records, masters and saves. Made in Zürich for Berlin.
License: MPL-2.0
URL: https://github.com/marcvannuffel/MuckeFM
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/muckefm-0.5.3.fwsc

%description
Five classics rebuilt: basses after the Moog Taurus and Minimoog, percussion after the DFAM, the Plaits drums, a 70s string machine. All synthesised, four tracks, scenes, 16 live FX. Play its demo songs in the browser first. A Companion records, masters and saves. Made in Zürich for Berlin.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.3-1
- update to Thu Dec 17 2026-1