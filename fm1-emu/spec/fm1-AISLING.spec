# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-AISLING.webp

Name: fm1-AISLING
Version: 1.13
Release: 1%{?dist}
Summary: Irish ambient music that plays itself for ever: harps, flute and drone. Eight pieces to steer, or play along. New in 1.13: a microphone over the piece, by a USB sound card; music from Addis Ababa, with a vibraphone, congas and the Addis pack, beside the Japanese (Engawa), Turkish (Bosphorus) and…
License: GPL-3.0
URL: https://github.com/stephencummins/fm1-aisling
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/aisling-1.13.fwsc

%description
Irish ambient music that plays itself for ever: harps, flute and drone. Eight pieces to steer, or play along. New in 1.13: a microphone over the piece, by a USB sound card; music from Addis Ababa, with a vibraphone, congas and the Addis pack, beside the Japanese (Engawa), Turkish (Bosphorus) and…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 29 2026 Yann Collette <ycollette.nospam@free.fr> - 1.13-1
- update to Tue Dec 29 2026-1