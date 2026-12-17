# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-Telegram_101.webp

Name: fm1-Telegram_101
Version: 857
Release: 1%{?dist}
Summary: Telegram 101: a 101-style lead, Dillo acid bass and synthesized 808 drums on the FM-1, with Band arrangements and one-bar knob-motion recording.
License: GPL-3.0
URL: https://github.com/TexasRADIO/telegram-101-fm1-firmware
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/telegram101-857.fwsc

%description
Telegram 101: a 101-style lead, Dillo acid bass and synthesized 808 drums on the FM-1, with Band arrangements and one-bar knob-motion recording.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 857-1
- update to Thu Dec 17 2026-1