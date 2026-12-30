# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SENPAI_PLAYER.webp

Name: fm1-SENPAI_PLAYER
Version: 1.1.4
Release: 1%{?dist}
Summary: A standalone music player and soundboard for the FM-1. Compress your own audio in the browser and store it in 480 KiB of internal flash. Per-track quality, waveform display, seeking, repeat and last-track memory. No SD card or hardware modification required.
License: GPL-3.0
URL: https://github.com/kosshii01/senpai-player
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/senpaiplayer-1.1.4.fwsc

%description
A standalone music player and soundboard for the FM-1. Compress your own audio in the browser and store it in 480 KiB of internal flash. Per-track quality, waveform display, seeking, repeat and last-track memory. No SD card or hardware modification required.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.4-1
- update to Wed Dec 30 2026-1