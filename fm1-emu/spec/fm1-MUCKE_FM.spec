# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# fm1-MUCKE_FM.webp

Name: fm1-MUCKE_FM
Version: 0.6.2
Release: 1%{?dist}
Summary: Five classics rebuilt, nothing sampled: basses after the Moog Taurus and Minimoog, percussion after the DFAM, Plaits drums, a 70s string machine. Press Play: eight demo songs, one click each. Our own installer adds the instruments and songs, the Companion records and masters, Claude plays it by MCP.
License: MPL-2.0
URL: https://github.com/marcvannuffel/MuckeFM
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/muckefm-0.6.2.fwsc

%description
Five classics rebuilt, nothing sampled: basses after the Moog Taurus and Minimoog, percussion after the DFAM, Plaits drums, a 70s string machine. Press Play: eight demo songs, one click each. Our own installer adds the instruments and songs, the Companion records and masters, Claude plays it by MCP.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Dec 18 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.2-1
- update to Fri Dec 18 2026-1