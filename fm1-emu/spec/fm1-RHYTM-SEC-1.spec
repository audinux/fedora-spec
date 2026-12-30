# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-RHYTM-SEC-1.webp

Name: fm1-RHYTM-SEC-1
Version: 1.4.3
Release: 1%{?dist}
Summary: Expressive rhythm section ideas fast. Pick one of 19 styles and it draws patterns from that genre's feel, which keep evolving as you play, over a bass line in your key. Breaks, builds and fills on a button, a DJ filter, MIDI clock sync and USB audio stems for your DAW.
License: GPL-3.0
URL: https://github.com/hamperj/rhytm-sec-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/rhytmsec1-1.4.3.fwsc

%description
Expressive rhythm section ideas fast. Pick one of 19 styles and it draws patterns from that genre's feel, which keep evolving as you play, over a bass line in your key. Breaks, builds and fills on a button, a DJ filter, MIDI clock sync and USB audio stems for your DAW.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.3-1
- update to Wed Dec 30 2026-1