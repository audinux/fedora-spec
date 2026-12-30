# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-AISLING.webp

Name: fm1-AISLING
Version: 1.13.1
Release: 1%{?dist}
Summary: Ambient music that plays itself for ever, starting in Ireland: harps, flute and drone. Eight pieces to steer, or play along. New in 1.13.1: squares behind the screen's pages in each pack's colours, and a koto on it. New in 1.13: a microphone over the piece, by a USB sound card; music from Addis…
License: GPL-3.0
URL: https://github.com/stephencummins/fm1-aisling
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/aisling-1.13.1.fwsc

%description
Ambient music that plays itself for ever, starting in Ireland: harps, flute and drone. Eight pieces to steer, or play along. New in 1.13.1: squares behind the screen's pages in each pack's colours, and a koto on it. New in 1.13: a microphone over the piece, by a USB sound card; music from Addis…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.13.1-1
- update to Wed Dec 30 2026-1