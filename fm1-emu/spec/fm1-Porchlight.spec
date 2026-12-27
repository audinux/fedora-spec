# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# fm1-Porchlight.webp

Name: fm1-Porchlight
Version: 0.6.7
Release: 1%{?dist}
Summary: An emo band in your hand. Porchlight turns the M-VAVE FM-1 into a Midwest emo groovebox, with two guitars, bass, drums, trumpet and more. Explore 25 presets, 100 arrangements and 256 variation settings. Play, tweak and build your own songs, or connect to your computer, plug in your guitar and take…
License: MIT
URL: https://github.com/andreashxc/porchlight
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/porchlight-0.6.7.fwsc

%description
An emo band in your hand. Porchlight turns the M-VAVE FM-1 into a Midwest emo groovebox, with two guitars, bass, drums, trumpet and more. Explore 25 presets, 100 arrangements and 256 variation settings. Play, tweak and build your own songs, or connect to your computer, plug in your guitar and take…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.7-1
- update to Sun Dec 27 2026-1